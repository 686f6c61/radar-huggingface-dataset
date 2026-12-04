# ruisv/rcdl-campplus

## Resumen

CAM++ zh-en para RK3588 es un modelo de extraccion de embeddings de hablante (speaker embedding) compilado especificamente para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv como parte del ecosistema RCDL, una libreria C++17 / Python para vision y voz en placas Rockchip. El modelo recibe audio de 16 kHz y devuelve un vector de 192 dimensiones de longitud unitaria que representa la identidad vocal; dos vectores se comparan mediante producto escalar, que equivale a su similitud coseno.

El modelo resuelve el problema de verificacion de hablante en el borde (edge), sin necesidad de exportar a ONNX ni de ejecutar el compilador de Rockchip en el dispositivo: el fichero `.rnpu` ya viene compilado y listo para cargar. La arquitectura subyacente es CAM++ (Context-Aware Masking++) de 3D-Speaker, exportada a ONNX por sherpa-onnx y recompilada por el compilador propio de RCDL a un grafo fp16 que se ejecuta directamente sobre el driver de kernel rknpu, prescindiendo de librknnrt y rknn-toolkit2.

Es relevante porque permite desplegar verificacion de hablante en tiempo real sobre hardware de bajo consumo (placas RK3588) con latencias medidas de 37,6 a 41,7 ms por ventana de 3 s, precision casi identica al modelo en coma flotante (coseno de 0,99997 en AISHELL-1) y licencia Apache-2.0 que permite redistribucion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (Context-Aware Masking++) de 3D-Speaker, compilada a grafo fp16 para NPU Rockchip |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 3,015 s de audio (300 tramas fbank de 80 dimensiones); audio mas largo se procesa en ventanas solapadas a media ventana y se promedian los embeddings |
| Tipos de cuantizacion | fp16 (unico formato publicado, `.rnpu`) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 (modelo CAM++ zh-en de 3D-Speaker); RCDL es Apache-2.0 e independiente |
| Formato de pesos | `.rnpu` (formato compilado propio de RCDL para NPU Rockchip); tamano 14,8 MB |
| Dimension del embedding | 192 dimensiones, longitud unitaria |
| Entrada | `[1, 300, 80]` fbank (Kaldi fbank, ventana Povey, muestras en [-1, 1], resta de la media por banda) |
| Salida | `[1, 192]` embedding de hablante |
| Frecuencia de muestreo | 16 kHz mono, sin resampler |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU) |
| Version minima de runtime | RCDL 0.3.1 o superior |

## Arquitectura y entrenamiento

El modelo es CAM++ (Context-Aware Masking++), una arquitectura de red neuronal para extraccion de embeddings de hablante desarrollada dentro del proyecto 3D-Speaker de ModelScope. CAM++ emplea un mecanismo de enmascaramiento contextual para agregar informacion a lo largo del eje temporal y producir un vector de hablante compacto y discriminativo. La variante publicada aqui es la version zh-en, entrenada para Mandarin e ingles, y se distribuye como un grafo fp16 compilado por el compilador de RCDL a partir de la exportacion ONNX de sherpa-onnx.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en un modelo de embedding). La innovacion tecnica destacable no esta en la arquitectura en si, sino en el pipeline de despliegue: el front-end (Kaldi fbank con ventana Povey, resta de la media por banda) se ejecuta en CPU dentro de RCDL, mientras que el grafo neuronal se ejecuta en la NPU mediante un runtime propio que conduce directamente el driver rknpu, sin las capas de librknnrt ni rknn-toolkit2. El modelo procesa ventanas de 3,015 s; los audios mas cortos se repiten para rellenar la ventana y los mas largos se segmentan en ventanas separadas media ventana entre si, promediando los embeddings unitarios resultantes.

## Capacidades

- Extraccion de embeddings de hablante: convierte audio de 16 kHz en un vector de 192 dimensiones de longitud unitaria que codifica la identidad vocal.
- Verificacion de hablante (speaker verification): la similitud coseno entre dos embeddings permite decidir si dos fragmentos corresponden al mismo hablante.
- Comparacion uno-a-uno mediante producto escalar de embeddings unitarios.
- Soporte bilingue zh / en en el mismo modelo (variante zh-en).
- Extraccion de caracteristicas fbank: el metodo `spk.features(pcm)` devuelve las caracteristicas `(frames, 80)` del front-end de forma independiente.
- Manejo de audio de duracion variable: relleno por repeticion para audios cortos y promediado por ventanas solapadas para audios largos.
- Ejecucion sobre NPU de RK3588 / RK3588S con un unico nucleo NPU.
- No soporta tool calling, function calling, agentes ni generacion de texto: es un modelo de extraccion de caracteristicas, no un LLM.

## Casos de uso

- Verificacion de identidad por voz en dispositivos empotrados: integrar el modelo en una placa RK3588 para autenticar al usuario comparando el embedding de una frase en vivo con el embedding de referencia almacenado, usando un umbral calibrado (tipicamente entre 0,3 y 0,5) y aprovechando la latencia de 37-41 ms por ventana.
- Control de acceso fisico: puertas o terminales que validan la identidad del hablante antes de desbloquear, ejecutando todo el pipeline en la propia placa sin enviar audio a la nube.
- Diarizacion de reuniones: segmentar una grabacion en ventanas solapadas, extraer un embedding por ventana y agrupar por similitud coseno para separar a los participantes; el soporte de ventanas largas mediante promediado lo hace adecuado para reuniones de varios minutos.
- Personalizacion de asistentes de voz: identificar al hablante en un asistente local basado en Kokoro u otro TTS/ASR para adaptar respuestas o preferencias por usuario.
- Deteccion de suplantacion o fraude telefonico: comparar el embedding de una llamada entrante con el perfil de referencia de un cliente para detectar discrepancias de identidad.
- Indexado y busqueda por voz en archivos de audio: generar embeddings para grandes volumenes de grabaciones y permitir busquedas de "quien habla" mediante similitud coseno, con coste energetico bajo al ejecutarse en NPU.
- Antirrobo o monitorizacion de presencia: verificar que la persona que habla en un dispositivo coincide con el propietario registrado, como capa adicional en sistemas de seguridad domotica.

## Benchmarks y rendimiento

| Metrica | RK3588S | RK3588 |
|---|---|---|
| Un clip de AISHELL-1 a embedding (total) | 45,5 ms | 41,2 ms |
| De lo anterior, una ejecucion del modelo (una ventana) | 41,7 ms | 37,6 ms |
| Coseno entre dos frases del mismo hablante | ≥ 0,869 | igual |
| Coseno entre un hablante y cualquier otro | ≤ 0,272 | igual |
| Coseno entre embedding NPU y modelo float (AISHELL-1) | 0,99997 | no disponible |

Condiciones de medida: paquetes conda de RCDL 0.3.0, runtime NPU propio de RCDL, un unico nucleo NPU, driver NPU 0.9.8; kernel BSP 6.1.118 en RK3588S y 6.1.141 en RK3588; gobernador de CPU en `performance` con el proceso fijado a los cuatro nucleos A76. Bajo el gobernador por defecto `schedutil`, las tareas que alternan NPU y CPU midieron hasta aproximadamente cuatro veces mas lentas, con los mismos resultados. Las voces de prueba fueron `zf_001` y `zm_010` de Kokoro (dos frases en Mandarin cada una) y dos hablantes de AISHELL-1.

No se han publicado resultados de benchmarks estandar (por ejemplo EER en VoxCeleb) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en la NPU del SoC Rockchip, no en GPU. El fichero compilado ocupa 14,8 MB.
- Hardware objetivo: Rockchip RK3588 o RK3588S (NPU integrada). No es compatible con GPU NVIDIA, AMD ni con CPU de proposito general como destino del grafo compilado.
- Memoria: no se especifica un requisito de RAM en la informacion disponible; el modelo es de 14,8 MB y el front-end fbank se ejecuta en CPU.
- Despliegue: mediante la libreria RCDL (version 0.3.1 o superior), instalable por conda desde `https://mirrors.ruis.ai/conda` y `conda-forge` en linux-aarch64. No requiere librknnrt ni rknn-toolkit2.
- Latencia: 41,7 ms por ventana de modelo en RK3588S y 37,6 ms en RK3588; 45,5 ms y 41,2 ms respectivamente para el pipeline completo de un clip de AISHELL-1.
- Throughput: no disponible de forma explicita; a partir de la latencia por ventana se puede estimar aproximadamente 24 ventanas por segundo en RK3588S y 26 en RK3588, aunque no se ha publicado una medida agregada.
- No cabe en GPU de consumo (RTX 4090, etc.) porque el formato `.rnpu` es especifico de la NPU Rockchip.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension embedding | Idiomas | Licencia | Hardware |
|---|---|---|---|---|---|
| CAM++ zh-en (este, RCDL) | CAM++ compilado fp16 | 192 | zh, en | Apache-2.0 | NPU RK3588 / RK3588S |
| CAM++ zh-en (3D-Speaker, original) | CAM++ | 192 | zh, en | Apache-2.0 | CPU / GPU (ONNX, PyTorch) |
| CAM++ zh-en (export sherpa-onnx) | CAM++ ONNX | 192 | zh, en | Apache-2.0 | CPU (ONNX Runtime) |
| ECAPA-TDNN (referencia habitual) | ECAPA-TDNN | 192 o 512 | multilingue segun checkpoint | varia (MIT, Apache-2.0) | CPU / GPU |

La diferencia principal frente al modelo original de 3D-Speaker y a la exportacion de sherpa-onnx es el formato y el destino de ejecucion: este build esta precompilado para la NPU de RK3588, con precision fp16 y una fidelidad de 0,99997 en coseno respecto al modelo float en AISHELL-1. Frente a ECAPA-TDNN, CAM++ es una alternativa mas reciente con mecanismo de enmascaramiento contextual, pero no se dispone en la informacion proporcionada de una comparacion numerica de EER entre ambos. No se dispone de datos de rendimiento comparativo con otros modelos en la informacion disponible.

## Limitaciones y advertencias

- Umbral no calibrado: la similitud coseno entre hablantes distintos y el mismo hablante depende del audio; el valor 0,4 del ejemplo es un punto de partida, no un umbral calibrado. Es imprescindible calibrar sobre el propio corpus.
- Solo audio de 16 kHz mono: no incluye resampler; audio de otra frecuencia o multicanal debe convertirse antes.
- Cobertura linguistica limitada a zh y en; el rendimiento en otros idiomas no esta documentado y podria degradarse.
- Riesgo de confusion entre hablantes con voces similares o en condiciones de ruido, solapamiento o canal telefonico; la separacion medida (≥ 0,869 mismo hablante, ≤ 0,272 distinto) se obtuvo con voces sinteticas de Kokoro y AISHELL-1, no con audio real diverso.
- Dependencia de hardware: el fichero `.rnpu` solo se ejecuta en NPU Rockchip RK3588 / RK3588S mediante RCDL; no es portable a otras plataformas sin recompilar desde ONNX.
- Dependencia de version: requiere RCDL 0.3.1 o superior; versiones anteriores no cargaran el modelo.
- Sensibilidad al gobernador de CPU: con `schedutil` por defecto, las tareas que alternan NPU y CPU pueden ser hasta cuatro veces mas lentas.
- Consideraciones de privacidad: los embeddings de voz son datos biometricos; su almacenamiento y tratamiento esta sujeto a normativa como el RGPD en la UE, aunque la licencia Apache-2.0 permita el uso comercial.
- Sin datos publicados de EER ni de robustez ante ruido, reverberacion o ataques de suplantacion (replay, deepfake de voz); no debe usarse como unico factor de autenticacion en entornos de alta seguridad.
- Audio vacio produce un vector todo ceros; debe validarse la entrada antes de comparar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-campplus
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion del stack NPU propio: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Version en chino de la documentacion NPU: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.zh.md
- Contrato de entrada de modelos: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Flags de compilacion del build: https://github.com/ruisv/rcdl/blob/main/scripts/fetch_models.sh
- Modelo TTS Kokoro usado en las pruebas: https://huggingface.co/ruisv/rcdl-kokoro
- 3D-Speaker (upstream): https://github.com/modelscope/3D-Speaker
