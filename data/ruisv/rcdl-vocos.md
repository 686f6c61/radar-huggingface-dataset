# ruisv/rcdl-vocos

## Resumen

rcdl-vocos es un vocoder Vocos de 16 kHz compilado específicamente para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv dentro del proyecto RCDL, una biblioteca en C++17 y Python para visión y voz en placas Rockchip que integra NPU, RGA y VPU en una tubería de copia cero. El modelo convierte espectrogramas mel en forma de onda PCM y actúa como la etapa final de la cadena de texto a voz Matcha-TTS zh-en del mismo autor.

Su relevancia radica en que elimina la fricción habitual del despliegue en edge: se distribuye ya compilado en dos formatos, `.rknn` (para el runtime oficial librknnrt) y `.rnpu` (para el runtime propio de RCDL), sin necesidad de exportar a ONNX ni de ejecutar rknn-toolkit2. El repositorio ocupa 0,1 GB y cada build pesa unos 26,6 MB en fp16. La arquitectura subyacente es Vocos, un vocoder basado en redes convolucionales y transformadas de Fourier que predice magnitud logarítmica y fase para reconstruir el audio mediante una ISTFT centrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocos (vocoder neuronal basado en convoluciones y representación en frecuencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de proceso de 256 tramas mel con solape de 32 tramas por lado (campo receptivo de 27 tramas) |
| Tipos de cuantizacion | fp16 (ambos builds) |
| Idiomas soportados | no disponible (el vocoder es independiente del idioma; el pipeline asociado Matcha-TTS zh-en cubre chino e inglés) |
| Licencia | Apache-2.0 (pesos y ficheros compilados); código Vocos bajo MIT |
| Formato de pesos | `.rknn` (26,6 MB) y `.rnpu` (26,4 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Vocos de gemelo-ai, un vocoder que opera en el dominio de la frecuencia en lugar de generar la forma de onda muestra a muestra. La entrada es un mel de 80 canales con hop de 256 a 16 kHz; la salida del grafo son dos tensores de forma `[1, 513, 256]`, uno con la magnitud logarítmica y otro con la fase bruta. El grafo compilado se detiene en la cabeza de salida: RCDL ejecuta en CPU el resto del procesamiento, que incluye exponenciación y recorte, cálculo de coseno y seno de la fase, y una ISTFT centrada con `n_fft` 1024 y hop 256.

Los pesos provienen del modelo upstream `vocos-16khz-univ`, publicado junto a Matcha-TTS zh-en en ModelScope por el mismo autor. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La decisión técnica destacable es mantener la trigonometría fuera del grafo: la fase bruta abarca aproximadamente ±42 radianes, un rango que un grafo en precisión reducida no representa con la suficiente exactitud para que coseno y seno salgan correctos, por lo que esos cálculos se realizan en coma flotante sobre CPU.

## Capacidades

- Síntesis de voz a partir de espectrogramas mel: convierte mel de 80 canales a 16 kHz en PCM float32 con 256 muestras por trama.
- Procesamiento de audio de longitud arbitraria: el runtime trocea el mel en ventanas de 256 tramas con solape de 32 tramas por lado; como el campo receptivo es de 27 tramas, las costuras entre ventanas son exactas.
- Ejecución en NPU: el grafo corre en la NPU del RK3588/RK3588S en fp16.
- Doble runtime: funciona sobre librknnrt (build `.rknn`) o sobre el runtime NPU propio de RCDL (build `.rnpu`), que solo requiere el driver de kernel rknpu de la imagen de la placa.
- Integración con texto a voz: se usa como vocoder de `ruisv/rcdl-matcha-tts` a través de `rcdl.TextToSpeech`.
- Conmutación transparente entre builds mediante la variable de entorno `RCDL_OPEN_NPU=1`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales: es un componente de síntesis de audio, no un modelo de lenguaje.

## Casos de uso

- Asistentes de voz en dispositivos empotrados: el vocoder convierte el mel generado por un modelo TTS en audio reproducible en la propia placa, con 53 ms para 3 s de mel (26 ms en NPU), lo que permite respuestas habladas de baja latencia sin depender de la nube.
- Lectura de textos en terminales industriales o paneles: integrado con Matcha-TTS zh-en, permite anunciar avisos, estados de máquina o instrucciones en chino e inglés sobre un RK3588S.
- Sistemas de megafonía y avisos en transporte público: la ventana de proceso de 256 tramas con solape exacto permite sintetizar locuciones de duración arbitraria sin artefactos en las costuras.
- Prototipado de pipelines TTS en edge: al distribuirse ya compilado, se puede evaluar la calidad del vocoder sin montar la cadena de exportación a ONNX ni rknn-toolkit2.
- Productos de accesibilidad: lectura en voz alta de contenido en dispositivos de bajo consumo basados en Rockchip, con licencia Apache-2.0 que permite redistribución comercial.
- Investigación en compiladores NPU: el par de builds `.rknn` y `.rnpu` sirve para comparar el runtime oficial de Rockchip con el compilador y runtime propios de RCDL sobre el mismo grafo.
- Integración en aplicaciones C++17 o Python existentes: la API `rcdl.VocosVocoder` acepta un array NumPy de mel y devuelve PCM float32, lo que simplifica su inclusión en servicios de audio ya desplegados en la placa.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| 3 s de mel a forma de onda | 53 ms (26 ms en NPU) | RK3588S, librknnrt 2.3.2, driver NPU 0.9.8, medido con `VocosVocoder` |
| Llamada de 256 tramas | 12,6 ms | RK3588S, build `.rnpu`, capas lineales y activaciones en NPU sin tránsito a CPU |
| Distancia espectral al modelo float | 0,17–0,32 dB | celdas audibles |

No se han publicado resultados de benchmarks de calidad de audio (MOS, PESQ) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3588 o RK3588S; el resto del pipeline (trigonometría e ISTFT) se ejecuta en CPU.
- VRAM: no aplica; el modelo reside en la memoria de la NPU y el repositorio completo ocupa 0,1 GB, con builds de 26,6 MB y 26,4 MB.
- GPU: no es compatible con GPU convencionales; está compilado exclusivamente para la NPU de Rockchip.
- No cabe en GPU de consumo: los formatos `.rknn` y `.rnpu` son específicos de la NPU Rockchip.
- Despliegue: mediante la biblioteca RCDL (paquete conda para linux-aarch64 desde el canal de ruis.ai), con `rcdl.VocosVocoder` para el vocoder y `rcdl.TextToSpeech` para el pipeline completo con Matcha-TTS.
- Runtime: librknnrt 2.3.2 y driver NPU 0.9.8 para el build `.rknn`; RCDL 0.3.0 o superior y el driver rknpu de la imagen de la placa para el build `.rnpu`.
- Latencia y throughput: 53 ms por cada 3 s de audio (26 ms en NPU) en RK3588S con el runtime oficial; 12,6 ms por llamada de 256 tramas en el runtime propio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-vocos (este) | Vocoder Vocos 16 kHz compilado para NPU RK3588 | no disponible | Ventana de 256 tramas mel, campo receptivo 27 | Apache-2.0 | Hugging Face, builds `.rknn` y `.rnpu` |
| vocos-16khz-univ (upstream) | Vocoder Vocos 16 kHz sin compilar | no disponible | no disponible | no disponible | ModelScope, junto a Matcha-TTS zh-en |
| Vocos (gemelo-ai) | Arquitectura y código de vocoder | no disponible | no disponible | MIT (código) | GitHub |
| Matcha-TTS zh-en | Modelo TTS completo (mel + vocoder) | no disponible | no disponible | no disponible | Hugging Face y ModelScope |

La comparativa se limita a las alternativas documentadas en la información disponible; no se dispone de datos de parámetros ni de benchmarks de calidad para establecer una comparación cuantitativa con otros vocoders.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en NPU Rockchip RK3588/RK3588S; no es ejecutable en GPU, CPU genérica ni otras NPU sin recompilación.
- Precisión reducida: el grafo corre en fp16, lo que introduce una distancia espectral de 0,17–0,32 dB frente al modelo en coma flotante en las celdas audibles.
- Trigonometría en CPU: coseno y seno de la fase se calculan fuera del grafo porque la fase bruta (±42 rad) no se representa con exactitud suficiente en precisión reducida; esto implica tránsito entre NPU y CPU en el pipeline.
- Datos de entrenamiento no divulgados: la licencia Apache-2.0 cubre los pesos y los ficheros compilados, pero el origen de los datos de entrenamiento es un vacío de información, no una restricción conocida.
- Idiomas: el vocoder es independiente del idioma, pero el pipeline TTS asociado (Matcha-TTS zh-en) está orientado a chino e inglés; no hay información sobre otros idiomas.
- Sin benchmarks de calidad perceptual: no se han publicado métricas MOS o PESQ en la información disponible.
- Ecosistema limitado: requiere la biblioteca RCDL y, para el build `.rknn`, librknnrt 2.3.2; el build `.rnpu` exige RCDL 0.3.0 o superior.
- Sin fila en la tabla de benchmarks de RCDL: el rendimiento del modelo solo consta en el changelog y en las mediciones de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-vocos
- Matcha-TTS zh-en (modelo TTS asociado): https://huggingface.co/ruisv/rcdl-matcha-tts
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Runtime NPU propio de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Compilador NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/NPU_COMPILER.md
- Recetas de compilación de voz en RCDL: https://github.com/ruisv/rcdl/tree/main/model_zoo/speech
- Modelo upstream en ModelScope: https://modelscope.cn/models/dengcunqin/matcha_tts_zh_en_20251010
- Arquitectura Vocos: https://github.com/gemelo-ai/vocos
