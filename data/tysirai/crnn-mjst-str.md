# tysirai/CRNN-MJST-STR

## Resumen

CRNN-MJST-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo el pipeline `image-to-text`. Se trata de una red neuronal convolucional recurrente (CRNN) de aproximadamente 8,33 millones de parametros, entrenada sobre los datasets sinteticos MJSynth-STR y SynthText-STR, y orientada a transcribir palabras o lineas de texto contenidas en imagenes a cadenas de caracteres.

El modelo se distribuye con pesos en formato safetensors y licencia Apache-2.0, y su model card reporta resultados en un conjunto amplio de benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y varios subconjuntos de Union14M-L). Su relevancia practica radica en que es un modelo pequeno, ligero y desplegable en CPU o GPU de consumo, adecuado para tareas de OCR de texto en escenas dentro de pipelines de vision por computador.

La arquitectura CRNN se remonta al trabajo de Shi et al. (2015), referenciado en las etiquetas del modelo (arXiv:1507.05717), y combina capas convolucionales para extraccion de caracteristicas visuales con capas recurrentes y una cabeza CTC para decodificacion de secuencias. No dispone de ventana de contexto conversacional ni de capacidades generativas: es un modelo discriminativo especializado en transcripcion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente con decodificacion CTC, segun la referencia arXiv:1507.05717) |
| Parametros totales | 8.333.861 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el autor no declara idiomas; los datasets de entrenamiento son sinteticos en caracteres latinos) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con restricciones (ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN descrito en arXiv:1507.05717: una pila de capas convolucionales que extrae un mapa de caracteristicas de la imagen de entrada, seguida de capas recurrentes (tipicamente LSTM bidireccional) que modelan la secuencia de caracteres, y una cabeza de salida con perdida CTC (Connectionist Temporal Classification) que permite alinear secuencias sin segmentacion previa a nivel de caracter. El numero total de parametros es de 8.333.861, lo que confirma un modelo compacto.

El entrenamiento se realizo sobre dos datasets sinteticos: `tysirai/MJSynth-STR` (variante de MJSynth) y `tysirai/SynthText-STR` (variante de SynthText). No se dispone de informacion sobre el numero exacto de tokens, imagenes, epocas, composicion del dataset, ni sobre si se aplico ajuste fino con RLHF/DPO (no aplica en un modelo discriminativo de OCR). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en imagenes (scene text recognition): transcripcion de palabras y lineas de texto en imagenes naturales o sinteticas.
- Salida en formato texto (image-to-text) mediante decodificacion CTC.
- Especializacion en texto horizontal y de orientacion estandar; el rendimiento cae drasticamente en texto curvo, multi-orientado o artistico (ver benchmarks).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas; el entrenamiento con datasets sinteticos latinos sugiere cobertura limitada a caracteres alfanumericos latinos.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras modalidades.

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo puede transcribir texto presente en fotografias de carteles, senales o etiquetas, aprovechando su entrenamiento en escenas sinteticas y su bajo coste computacional para ejecutarse en dispositivos con recursos limitados.
- Lectura de matriculas y numeros de serie en imagenes: al estar entrenado con caracteres alfanumericos y obtener buena precision en IC03 (89,28 % de word accuracy), es util para extraer identificadores en imagenes controladas.
- Preprocesado de pipelines de OCR documental: puede actuar como primer paso para localizar y transcribir texto en recortes de imagen antes de un OCR de documento completo, reduciendo el coste frente a modelos de vision-lenguaje de mayor tamano.
- Indexacion de imagenes en repositorios: extraer el texto visible en imagenes de un catalogo o archivo para permitir busqueda por palabras clave, con un modelo de 8,3 M de parametros facil de integrar en servicios backend.
- Automatizacion de inventario en retail: leer etiquetas y codigos impresos en fotografias de productos tomadas en condiciones relativamente controladas, donde el texto es horizontal y legible.
- Analisis de capturas de pantalla y formularios simples: transcribir campos de texto en capturas con tipografia limpia, usando el modelo como componente ligero dentro de un flujo de extraccion de datos.
- Prototipado e investigacion en STR: servir como linea base reproducible (licencia Apache-2.0, pesos safetensors, benchmarks publicados en el leaderboard del autor) para comparar tecnicas de reconocimiento de texto en escenas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard `TysirAI str board 2026.6` (run `85c6b1511ea93750`), no verificados de forma independiente:

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K (test) | 82,17 | 94,02 |
| SVT (test) | 82,53 | 93,72 |
| IC03 (test) | 89,28 | 94,58 |
| IC13 (test) | 84,38 | 92,91 |
| IC15 (test) | 62,25 | 82,66 |
| SVTP (test) | 68,06 | 87,30 |
| CUTE80 (test) | 62,85 | 80,75 |
| SVHN (test) | 58,80 | 60,13 |
| COCO-Text-V2 (valid) | 51,51 | 69,59 |
| TextZoom (test) | 78,22 | 89,30 |
| Union14M-L curve | 3,87 | 30,85 |
| Union14M-L multi-oriented | 0,44 | 8,49 |
| Union14M-L artistic | no disponible (truncado en la informacion) | no disponible |

Los resultados muestran un rendimiento solido en benchmarks de texto horizontal y limpio (IC03, IC13, IIIT5K, SVT) y una caida muy pronunciada en los subconjuntos dificiles de Union14M-L (texto curvo, multi-orientado y artistico), lo que es coherente con un CRNN entrenado unicamente con datos sinteticos y sin mecanismos de correccion de orientacion o rectificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 8,33 M de parametros, la huella en memoria es muy reducida (del orden de decenas de MB en fp32, menos aun en fp16); no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo puede ejecutarse en GPU de consumo como RTX 3060, RTX 4090 o incluso en iGPU, y tambien en CPU.
- Cabe en consumer GPU: si, con amplio margen, en practicamente cualquier GPU de consumo e incluso en dispositivos embebidos.
- Opciones de despliegue: no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo CRNN de vision); el despliegue habitual seria via PyTorch/safetensors con la libreria `tysirai` indicada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales frente a otros modelos CRNN o STR en la informacion proporcionada. Como referencia cualitativa, los modelos CRNN clasicos de la literatura (Shi et al., 2015) manejan ordenes de magnitud similares de parametros y se evaluan en los mismos benchmarks (IIIT5K, SVT, IC03, IC13, IC15), pero no se han publicado cifras comparativas en esta ficha.

| Modelo | Parametros | Contexto | Word accuracy IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRNN-MJST-STR (tysirai) | 8,33 M | no aplica | 82,17 | Apache-2.0 (pesos) | Hugging Face |
| CRNN original (Shi et al., 2015) | no disponible | no aplica | no disponible en esta ficha | no disponible | paper |
| Alternativas STR modernas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento exclusivo con datos sinteticos (MJSynth-STR, SynthText-STR) puede introducir sesgos hacia tipografias y condiciones de iluminacion sinteticas, con menor generalizacion a escenas reales complejas.
- Riesgo de alucinacion: al ser un modelo discriminativo CTC, no genera texto libre, pero puede producir transcripciones incorrectas o caracteres espurios en imagenes de baja calidad, con especial incidencia en texto curvo, multi-orientado o artistico (word accuracy inferior al 1 % en Union14M-L multi-oriented y artistic).
- Limitaciones de contexto o idioma: no hay soporte multilingue declarado; el vocabulario se limita presumiblemente a caracteres latinos alfanumericos. No maneja contexto conversacional.
- Restricciones de licencia: aunque el codigo y los pesos son Apache-2.0, los datos de entrenamiento tienen restricciones: MJSynth con licencia desconocida y SynthText bajo VGG Terms of Access, grupo 2 (solo investigacion, sin uso comercial). Esto puede afectar al uso comercial del modelo derivado, por lo que conviene revisar la situacion legal antes de desplegarlo en produccion.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`); el rendimiento en dominios reales (texto curvo, multi-orientado, artistico) es muy bajo; no se documentan procesos de cuantizacion ni optimizaciones de despliegue; y la model card aparece truncada en la informacion disponible, por lo que pueden faltar detalles relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CRNN-MJST-STR
- Paper de referencia CRNN: https://arxiv.org/abs/1507.05717
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
