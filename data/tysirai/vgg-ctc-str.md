# tysirai/VGG-CTC-STR

## Resumen

VGG-CTC-STR es un modelo de reconocimiento de texto en escena (Scene Text Recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve la tarea de image-to-text: dada una imagen que contiene texto, devuelve la cadena de caracteres correspondiente. Es un modelo compacto, con 5.570.853 parametros, pensado para ser ligero y desplegable en entornos con recursos limitados.

La arquitectura combina un extractor de caracteristicas de tipo VGG con una cabeza de decodificacion CTC (Connectionist Temporal Classification), un esquema clasico y bien establecido en reconocimiento de texto. Se ha entrenado sobre los datasets sinteticos MJSynth y SynthText, que son la base habitual para preentrenar modelos STR antes de ajustarlos a dominios reales.

Es relevante ahora por su tamano reducido y su licencia Apache-2.0, que permiten integrarlo en pipelines de OCR sin restricciones comerciales y con requisitos de hardware minimos. No obstante, sus resultados en benchmarks de texto curvo, multi-orientado o artistico son muy bajos, lo que lo situa como una solucion para texto horizontal relativamente limpio y no como un OCR universal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo VGG con cabeza de decodificacion CTC |
| Parametros totales | 5.570.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma clasico de reconocimiento de texto en escena: una red convolucional de tipo VGG extrae un mapa de caracteristicas de la imagen de entrada y una capa CTC transforma esa secuencia de features en la cadena de texto final, sin necesidad de segmentacion explicita por caracteres. Este diseno es eficiente y adecuado para imagenes de una sola linea de texto.

El entrenamiento se realizo sobre MJSynth y SynthText, dos datasets sinteticos generados por composicion de texto sobre fondos variados. No se dispone de informacion sobre el numero de tokens o muestras, la composicion exacta del dataset, ni sobre si hubo etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en esta tarea). La model card no detalla innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text) sobre lineas de texto horizontales.
- Decodificacion CTC sin segmentacion previa de caracteres.
- Salida de cadena de texto directa a partir de la imagen recortada de la linea.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- Capacidades multilingues: no disponibles (entrenado sobre datasets sinteticos en ingles, segun la convencion de MJSynth y SynthText).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de tickets y recibos: recortando la linea de texto y pasandola al modelo, se obtiene la cadena para su volcado a un sistema de gestion; es adecuado por su bajo coste computacional y su buen rendimiento en texto horizontal limpio (word accuracy superior al 80 % en IC03 e IC13).
- Lectura de matriculas y placas en imagenes controladas: para texto horizontal y con buena resolucion, el modelo ofrece una precision razonable; requiere preprocesado de recorte y correccion de perspectiva.
- Extraccion de texto de capturas de pantalla y documentos escaneados: al tratarse de texto horizontal y limpio, encaja con el perfil de entrenamiento sintetico del modelo.
- Preprocesado en pipelines de OCR mas complejos: puede usarse como primer detector-reconocedor para lineas simples, dejando los casos curvos o artisticos a modelos especializados.
- Prototipado rapido y pruebas de concepto: con 5,5 M de parametros se puede ejecutar en CPU o en GPUs de gama baja, lo que facilita iterar sin infraestructura dedicada.
- Clasificacion y enrutado de documentos: reconocer palabras clave en imagenes de formularios para dirigirlos al flujo correcto, aprovechando la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 76,47 | 91,23 |
| SVT | 75,43 | 90,54 |
| IC03 | 81,53 | 90,36 |
| IC13 | 81,55 | 91,53 |
| IC15 | 52,62 | 77,62 |
| SVTP | 56,59 | 81,99 |
| CUTE80 | 51,39 | 76,76 |
| SVHN | 42,44 | 44,58 |
| COCO-Text-V2 (valid) | 39,98 | 62,77 |
| TextZoom | 71,84 | 85,17 |
| Union14M-L curve | 2,39 | 28,59 |
| Union14M-L multi-oriented | 0,29 | 5,74 |
| Union14M-L artistic | 15,44 | no disponible en la informacion |

Los resultados son solidos en benchmarks de texto horizontal relativamente controlado (IC03, IC13, IIIT5K, SVT) y caen drasticamente en texto curvo, multi-orientado o artistico, lo que confirma el sesgo del entrenamiento sintetico hacia lineas horizontales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (5,5 M de parametros, aproximadamente 22 MB de pesos en FP32); en la practica cabe en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, sin problemas, e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: al usar la libreria `tysirai` y pesos safetensors, el despliegue depende de esa libreria; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (no disponibles para esta tarea).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, los modelos STR clasicos basados en CNN + CTC (por ejemplo, variantes de CRNN) comparten el mismo enfoque y perfil de rendimiento, pero no se aportan cifras verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VGG-CTC-STR | 5.570.853 | no aplica | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en texto curvo (2,39 % word accuracy en Union14M-L curve) y multi-orientado (0,29 %), por lo que no es apto para escenas naturales complejas.
- Rendimiento bajo en texto artistico (15,44 %) y en imagenes de calle tipo SVHN (42,44 %), lo que limita su uso en fotografia urbana.
- Entrenado solo con datos sinteticos (MJSynth, SynthText); puede generalizar mal a dominios reales no vistos.
- Riesgo de alucinacion de caracteres: la decodificacion CTC puede producir cadenas plausibles pero incorrectas en imagenes borrosas o con ruido.
- Sesgos conocidos: no documentados, pero el sesgo hacia texto horizontal en ingles derivado de los datos sinteticos es previsible.
- Licencia Apache-2.0 permite uso comercial del codigo y los pesos, pero la procedencia de los datos de entrenamiento figura como `unknown`, lo que conviene revisar antes de un despliegue en produccion.
- No se documentan idiomas soportados; el modelo no esta disenado para texto multilingue ni para escrituras no latinas.
- La libreria `tysirai` es necesaria para cargar el modelo, lo que anade una dependencia no estandar frente a frameworks como PyTorch o Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/VGG-CTC-STR
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado en los tags (arxiv:1904.01906): https://arxiv.org/abs/1904.01906
