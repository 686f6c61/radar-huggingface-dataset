# Suarify/kuih-tts-yana-rojak-9mb-v0.1

## Resumen

kuih-tts-yana-rojak-9mb-v0.1 es un modelo de síntesis de voz (text-to-speech) de código abierto publicado por Suarify el 22 de diciembre de 2026. Implementa una voz femenina concreta ("Yana", definida como la voz de referencia inicial) y está diseñado para generar audio en un entorno multilingüe de Malasia y Singapur conocido como "rojak": inglés local, malayo (BM) y chino mandarín (ZH), además de mezclas de dos y tres idiomas en una misma frase.

La propuesta técnica es minimalista y orientada al despliegue en dispositivos: el modelo se distribuye como un único archivo ONNX cuantizado a int8 de 9,27 MB, lo que permite inferencia en CPU sin GPU dedicada. Incluye controles explícitos de velocidad, tono (en semitonos) y rango de movimiento tonal, y aplica un post-filtro de ecualización fuera del grafo ONNX para igualar la curva espectral de la voz clonada respecto a la referencia.

Su relevancia actual radica en dos factores: por un lado, cubre un nicho poco atendido por los TTS comerciales (code-switching EN/BM/ZH típico del sudeste asiático) y por otro, su tamaño permite integrarlo en aplicaciones locales, embebidas o de bajo coste, con licencia Apache-2.0 y sin necesidad de token de Hugging Face. La contrapartida es que se trata de una versión experimental (v0.1) con evaluación limitada a CER de ASR sobre frases sueltas y sin verificación auditiva humana declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: etapa de texto + etapa de sonido basada en GAN, ajustada a partir de la voz de referencia v0.2 ("direct route") |
| Parametros totales | no disponible (repo de 0,0 GB; el modelo int8 soportado pesa 9,27 MB según la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 ONNX (único formato publicado) |
| Idiomas soportados | Inglés local (EN_LOCAL), malayo (BM), chino de Malasia (ZH_MY) y mezclas EN/BM, ZH/EN, ZH/BM y trilingüe (sin metadatos de idioma en la ficha de HF) |
| Licencia | Apache-2.0 (salvo fuentes upstream declaradas: CC BY-SA 4.0 para léxicos Wiktionary/Hokkien, CC BY 4.0 para fuentes de cantonés) |
| Formato de pesos | ONNX (archivo `yana_v1_int8.onnx`, no incluido en git; debe copiarse junto a `synth.py`) |

Datos adicionales de la model card: salida a 24 kHz mono; control de voz con `K 64` (referencia de la voz Yana); entradas del grafo `input_ids` (int64, `[1,T]`), `speed` (float32, `[1]`), `pitch` (float32, `[1]`, en semitonos, valor por defecto 0) y `range` (float32, `[1]`, por defecto 1).

## Arquitectura y entrenamiento

El modelo sigue lo que el autor denomina "ruta directa": una etapa de texto y una etapa de sonido implementada como GAN. La etapa de sonido se ajustó a partir de la voz de referencia v0.2 directamente sobre aproximadamente 2.000 clips clonados de la voz Yana procedentes de la cuenta de Kaggle `seanlon`. La fase de ajuste de la etapa de sonido estuvo limitada a 110 minutos de cómputo, con 2.651 pasos y una evolución de la pérdida `held_spec_loss` de 4,36 a 2,27. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá del origen de los clips ni si se emplearon técnicas de RLHF o DPO, que en un TTS especializado no son de aplicación habitual.

El control de tono se implementa mediante tres parámetros numéricos: `speed` (factor de velocidad; 1 es normal y valores mayores aceleran la síntesis), `pitch` (desplazamiento en semitonos, por defecto 0) y `range` (amplitud del movimiento tonal: 0,5 produce un tono más plano y 1,5 un tono más animado). La ecualización no forma parte del grafo ONNX: se aplica como post-filtro en `synth.py` con tres modos (`match`, `bright`, `off`). El modo `match` es una curva por voz ajustada sobre 120 clips retenidos comparando estudiante frente a clon, con diferencias de hasta ~1 dB; `bright` añade una elevación de ~3 dB alrededor de 3,2 kHz; `off` entrega la salida cruda. El modo por defecto es `pitch 0` con `eq match`.

## Capacidades

- Síntesis de voz (TTS) a 24 kHz mono a partir de texto con identificadores de vocabulario v1.1 tras la capa local.
- Multilingüe y code-switching: genera frases en malayo, inglés local y chino de Malasia, así como mezclas de dos y tres idiomas dentro de la misma oración.
- Control de prosodia: velocidad (`speed`), tono en semitonos (`pitch`) y rango de variación tonal (`range`).
- Post-procesado de voz: tres curvas de ecualización (`match`, `bright`, `off`) implementadas fuera del modelo.
- Ejecución en CPU mediante ONNX Runtime (dependencia declarada `onnxruntime`), sin requisito de GPU.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada, clonación de voz en tiempo de inferencia ni streaming nativo.
- No se declara soporte de selección de hablante: la única voz incluida es Yana.

## Casos de uso

- **Atención al cliente en comercios de Malasia y Singapur**: el modelo puede leer avisos y respuestas de soporte en una única voz con mezclas naturales de inglés, malayo y chino (por ejemplo, "Tolong check email dulu, I need the report by petang ni"), situación habitual en call centers y bots de mensajería de la región.
- **Sistemas de megafonía y avisos en tiendas o transporte**: al pesar 9,27 MB y ejecutarse en ONNX Runtime sobre CPU, se puede incrustar en quioscos, altavoces inteligentes o microcontroladores con Linux para anuncios en varios idiomas sin conexión a la nube.
- **Doblaje y locución de contenido corto en redes sociales**: con control de tono y rango, se pueden generar locuciones con entonación más animada (`range 1.5`) o más plana (`range 0.5`) para vídeos cortos, adaptando la velocidad con `speed` para encajar en una duración objetivo.
- **Lectura de textos mixtos en aplicaciones educativas**: el soporte de code-switching permite leer materiales didácticos que alternan chino y malayo o inglés y malayo, algo que los TTS monolingües fuerzan a cambiar de voz a mitad de frase.
- **Pruebas de accesibilidad en interfaces locales**: integrado como backend en aplicaciones de lectura de pantalla para usuarios de Malasia, ofrece voz femenina en idiomas locales sin necesidad de licencias comerciales.
- **Generación de datos sintéticos para entrenamiento de ASR**: las muestras de audio etiquetadas por idioma (`BM`, `EN_LOCAL`, `ZH_MY`, `MIX_*`) permiten ampliar corpus de reconocimiento de voz en variedades locales con diversidad de prosodia controlada.
- **Prototipado de productos de voz con presupuesto cero**: al ser Apache-2.0 y no requerir token de HF, permite integrar un TTS en prototipos comerciales o de investigación sin coste de licencia.

## Benchmarks y rendimiento

La model card reporta una evaluación de CER (Character Error Rate) sobre transcripción automática de 10 frases de texto (modo `eq off`), con mediana de 0,00. No hay comparaciones con modelos de terceros ni benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a un TTS).

| Idioma | CER | Frase de ejemplo |
|---|---|---|
| BM | 0,0 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0,088 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0,0 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0,0 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0,0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0,0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0,056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS (servicio al cliente) | 0,0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0,0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0,0 | 请问你们几点开门？ |

Nota metodológica: se trata de CER medido con ASR sobre 10 frases únicas, una muestra muy reducida que no mide naturalidad, inteligibilidad percibida ni MOS. El autor declara explícitamente que la voz "no ha sido revisada a oído por el propietario".

## Requisitos de hardware

- **VRAM estimada**: 0 GB; el modelo es ONNX int8 de 9,27 MB y está diseñado para inferencia sobre CPU con `onnxruntime`.
- **GPU recomendadas**: no aplica; no se declara soporte de ejecución en GPU como vía principal. Cualquier GPU compatible con ONNX Runtime (NVIDIA con CUDA, Apple con CoreML, etc.) sería funcional pero no está documentada.
- **GPU de consumo**: cabe en cualquier CPU de portátil, mini-PC, Raspberry Pi 4/5 o incluso MCU con al menos decenas de MB de RAM libre, dado el tamaño del modelo. En GPUs de consumo tan solo añade requisitos propios de ONNX Runtime.
- **Opciones de despliegue**: `onnxruntime` (Python), con el script `synth.py` del repositorio `suarify/kuih-tts`. No hay integración oficial con vLLM, Ollama, llama.cpp, TGI ni servidores HTTP, y no se han publicado formatos GGUF.
- **Latencia y throughput**: no disponibles. La model card no aporta tiempos de inferencia ni RPM por CPU.
- **Dependencias de entorno**: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, herramientas de segmentación y fonemas para mandarín.

## Comparativa con modelos similares

No se dispone de benchmarks ni de información de terceros sobre modelos TTS comparables en la ficha proporcionada. La siguiente tabla contrasta únicamente los datos que sí aparecen en la información disponible frente a modelos de la misma categoría (TTS multilingüe del sudeste asiático) solo allí donde constan; el resto queda como no disponible.

| Característica | kuih-tts-yana-rojak-9mb-v0.1 | Otros TTS multilingües de la región | TTS open source de propósito general |
|---|---|---|---|
| Parámetros | no disponible (9,27 MB int8) | no disponible | no disponible en esta ficha |
| Contexto | no disponible (TTS por frase) | no disponible | no disponible en esta ficha |
| Idiomas | EN_LOCAL, BM, ZH_MY y mezclas | no disponible | no disponible en esta ficha |
| Licencia | Apache-2.0 | no disponible | no disponible en esta ficha |
| Formato de pesos | ONNX int8 | no disponible | no disponible en esta ficha |
| Despliegue CPU | Sí, vía ONNX Runtime | no disponible | no disponible en esta ficha |
| CER publicado | 0,00 mediano (10 frases, ASR) | no disponible | no disponible en esta ficha |

Nota: la ausencia de datos de comparativas en la model card impide presentar una tabla cuantitativa; el lector debe tratar cualquier benchmark numérico de otros TTS publicados en otras fuentes con cautela antes de comparar directamente con este modelo.

## Limitaciones y advertencias

- **Estado experimental v0.1**: el autor advierte explícitamente de que la voz "no ha sido revisada a oído por el propietario", por lo que la calidad percibida real no está verificada.
- **Evaluación muy reducida**: los CER provienen de 10 frases; una métrica de CER con ASR no mide naturalidad, prosodia ni MOS, y no se han publicado métricas subjetivas.
- **Sesgos y representación**: la única voz incluida es femenina ("Yana") y correspondiente a un dialecto/acento concreto (malayo y chino de Malasia con peculiaridades locales en inglés). No se documentan sesgos etarios, de género ni dialectales, ni políticas de exclusión.
- **Riesgo de alucinación acústica**: como la evaluación es CER sobre frases cortas, pueden aparecer omisiones, artefactos o pronunciaciones incorrectas en texto largo, símbolos, números o nombres propios no cubiertos por el vocabulario.
- **Limitaciones de contexto y longitud**: la ventana de contexto no está documentada; el uso previsto es síntesis por frase o fragmentos cortos, no narración de textos extensos en una sola inferencia.
- **Cobertura de idiomas**: no hay soporte para castellano ni para la mayoría de lenguas europeas; su utilidad quedaría restringida al código publicado o a mezclas con EN_LOCAL.
- **Licencias upstream**: aunque el modelo y el código se publican bajo Apache-2.0, la model card señala excepciones por fuentes de léxicos (CC BY-SA 4.0 para Wiktionary/Hokkien y CC BY 4.0 para fuentes de cantonés). Cualquier redistribución debe revisar `LICENSE` y `NOTICE` en el repositorio GitHub `suarify/kuih-tts`.
- **Sin garantías**: el modelo se entrega "AS IS", sin garantía implícita ni explícita y sin responsabilidad del autor por el uso.
- **Dependencias de inferencia**: requiere copiar manualmente `yana_v1_int8.onnx` junto a `synth.py` (los `.onnx` están excluidos de git), instalar `misaki==0.9.4` y las herramientas de segmentación y fonemas para mandarín, y no se ofrece script de descarga ni pesos en el repo de Hugging Face (tamaño declarado: 0,0 GB). Este último punto es crítico: el archivo no es accesible desde la página del modelo y hay que obtenerlo por otro canal.
- **Sin soporte de clonación ni de varias voces**: solo existe la voz Yana; no hay API para cambiar hablante ni para clonar nuevas voces.
- **Etiqueta de licencia y metadatos**: la ficha de HF no declara idiomas ni pipeline; conviene verificar el frontmatter del README antes de integrarlo en producción.
- **Disponibilidad y mantenimiento**: el repositorio tiene 0 descargas y 0 likes en la fecha de la consulta; el mantenimiento y la evolución a v1.0 no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio incluidas en la model card:
  - BM: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/01_BM.wav
  - EN local: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/02_EN_LOCAL.wav
  - ZH de Malasia: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/03_ZH_MY.wav
  - Mezcla EN/BM: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/04_MIX_EN_BM.wav
  - Mezcla ZH/EN: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/05_MIX_ZH_EN.wav
  - Mezcla ZH/BM: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/06_MIX_ZH_BM.wav
  - Mezcla trilingüe: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/07_MIX_TRI.wav
  - Servicio al cliente: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/08_BUS.wav
  - EN local (segundo): https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/09_EN_LOCAL.wav
  - ZH de Malasia (segundo): https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/10_ZH_MY.wav
- Cuenta de Kaggle referida como origen de los clips de clonación: usuario `seanlon` (no se proporciona URL directa)
- Artículo científico: no disponible
- Demo interactiva adicional: no disponible
