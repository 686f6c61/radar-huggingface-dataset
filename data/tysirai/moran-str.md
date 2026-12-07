# tysirai/MORAN-STR

## Resumen

MORAN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Se trata de un modelo de vision especializado en la tarea image-to-text: recibe una imagen que contiene texto (una senal de trafico, un cartel, un producto, una matricula) y devuelve la cadena de caracteres transcrita. Con 20.359.635 parametros, es un modelo compacto orientado a inferencia ligera, no un modelo de lenguaje generativo de proposito general.

El modelo se distribuye con pesos en formato safetensors, licencia MIT y un pipeline declarado como "hosted" dentro de la libreria propia del autor (tysirai). No se especifica arquitectura interna, longitud de contexto ni idiomas soportados en la informacion disponible; por el nombre y la tarea, la familia MORAN hace referencia a la linea de reconocedores de texto basados en atencion y rectificacion, pero no hay confirmacion explicita en la model card.

Su relevancia practica esta en el rendimiento declarado sobre los benchmarks clasicos de STR: 91,1 % de word accuracy en IIIT5K y 91,17 % en IC03, con caidas notables en escenas mas dificiles (69,23 % en IC15, 49,23 % en SVHN y 1,24 % en el subconjunto multi-oriented de Union14M-L). Es, por tanto, una opcion util para OCR de texto recto o ligeramente inclinado en entornos controlados, y poco adecuada para texto curvo, artistico o muy rotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, familia MORAN) |
| Parametros totales | 20.359.635 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos; datos de entrenamiento: desconocido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. El identificador MORAN-STR sugiere la familia de reconocedores MORAN (Multi-Object Rectified Attention Network), que combina una red de rectificacion de imagen con un decodificador basado en atencion, pero esta afirmacion no se confirma en la informacion proporcionada. El recuento de parametros (20,36 M) es coherente con un reconocedor ligero de este tipo, no con un transformer multimodal de gran escala.

En cuanto a datos, la model card declara entrenamiento sobre los datasets sinteticos MJSynth y SynthText, habituales en STR. No se especifica el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en esta tarea). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text): transcripcion de cadenas de caracteres a partir de recortes de imagen que contienen texto.
- Optimizado para texto recto o con inclinacion moderada, segun los resultados en IIIT5K, IC03, IC13 y SVT.
- Rendimiento limitado en texto curvo, multi-orientado o artistico (ver benchmarks).
- No dispone de tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del OCR.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir lineas de texto en imagenes de documentos con orientacion recta, donde su word accuracy supera el 91 % en IIIT5K e IC03.
- Lectura de matriculas y senalizacion en entornos controlados: adecuado para texto impreso y bien iluminado; conviene evitar escenas muy rotadas por su bajo rendimiento en multi-oriented (1,24 %).
- Extraccion de texto en capturas de pantalla y UI: la naturaleza recta del texto de interfaz encaja con los puntos fuertes del modelo en benchmarks de texto recto.
- Preprocesado en pipelines de OCR de recibos y tickets: util como primer reconocedor para recortes de linea, con un modelo de deteccion previo que aisle el texto.
- Indexacion de carteles y rotulos en fotografia urbana moderada: funciona razonablemente en SVT (84,54 %) e IC13 (88,77 %), aunque no en escenas muy complejas.
- Anotacion asistida de datasets de STR: al ser ligero (20,36 M de parametros, repo de 0,1 GB), puede ejecutarse en lote para pre-etiquetar imagenes y revisar manualmente los casos dudosos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el leaderboard TysirAI STR 2026.3:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 91,10 | 97,08 |
| SVT | 84,54 | 94,00 |
| IC03 | 91,17 | 95,01 |
| IC13 | 88,77 | 94,20 |
| IC15 | 69,23 | 85,30 |
| SVTP | 75,50 | 89,03 |
| CUTE80 | 79,51 | 90,24 |
| SVHN | 49,23 | 51,66 |
| COCO-Text-V2 (valid) | 55,21 | 72,01 |
| TextZoom | 82,59 | 90,56 |
| Union14M-L curve | 16,41 | 54,47 |
| Union14M-L multi-oriented | 1,24 | 14,76 |
| Union14M-L artistic | 32,33 | 72,22 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 20,36 M de parametros; en la practica, unos pocos cientos de MB incluyendo buffers de activacion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer y en dispositivos de borde.
- Opciones de despliegue: al no estar integrado en frameworks estandar como vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje), el despliegue habitual seria via PyTorch/TorchScript o exportacion a ONNX, segun lo que permita la libreria tysirai.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. Como referencia cualitativa, la familia de reconocedores STR incluye propuestas como CRNN, ASTER, MORAN y SATRN, pero no se aportan metricas de estos modelos en la documentacion disponible para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Word accuracy IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MORAN-STR | 20,36 M | no disponible | 91,10 % (declarado) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en texto multi-orientado (1,24 % de word accuracy en Union14M-L multi-oriented) y bajo en texto curvo (16,41 %); no usar en escenas con rotaciones fuertes.
- Resultados pobres en SVHN (49,23 %) y COCO-Text-V2 (55,21 %), lo que sugiere dificultades con texto en entornos naturales y digitos en escenas reales.
- Los benchmarks estan declarados por el autor y marcados como no verificados; conviene reproducirlos antes de usarlos en produccion.
- No se documentan sesgos conocidos ni evaluaciones de robustez; el riesgo de alucinacion existe en forma de transcripciones incorrectas, especialmente en imagenes de baja calidad.
- No se especifican los idiomas soportados; no asumir multilingue sin validacion previa.
- La licencia MIT cubre codigo y pesos, pero la procedencia de los datos de entrenamiento figura como "unknown", lo que puede ser un caveat para uso comercial en entornos con requisitos estrictos de trazabilidad.
- Modelo con muy poca traccion (74 descargas, 0 likes) y sin pipeline estandar declarado; la integracion dependera de la libreria tysirai.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MORAN-STR
- Leaderboard de resultados STR del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia citado en los tags (arXiv:1901.03003): https://arxiv.org/abs/1901.03003
- Dataset MJSynth: no disponible enlace directo en la informacion proporcionada
- Dataset SynthText: no disponible enlace directo en la informacion proporcionada
