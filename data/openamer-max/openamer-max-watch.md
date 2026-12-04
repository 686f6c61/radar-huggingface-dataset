# openamer-max/openamer-max-watch

## Resumen

OpenAmer-Watch es un ajuste fino mediante LoRA del modelo Qwen3-0.6B, desarrollado por openamer-max, orientado a un asistente local-first de escritorio y movil. El modelo resuelve un problema muy concreto: responder con precision a preguntas sobre el producto OpenAmer (instalacion, plataformas, costes, privacidad, licencia) en aleman y bosnio, manteniendo el idioma de la pregunta y respetando formatos de respuesta estrictos. Con 596 millones de parametros, es la variante mas pequena de una familia que va de 0,6B a 32B.

La relevancia actual no esta en su capacidad general —de hecho, rinde ligeramente por debajo de la base sin entrenar en tareas generales— sino en su estrategia de entrenamiento: 15 etapas de ajuste guiadas por errores, con un LoRA de rango 128 y 161 millones de parametros entrenables, hasta alcanzar 45/45 en un conjunto de evaluacion congelado de preguntas de producto. El autor documenta abiertamente el sobreajuste a ese conjunto y publica un segundo conjunto limpio de 20 casos donde el modelo obtiene 12/20.

Se distribuye como GGUF Q8_0 (639 MB) para ejecucion offline con Ollama, sin cuenta ni clave de API, bajo licencia Apache-2.0. Su contexto de entrenamiento alcanza los 40.960 tokens, con una medicion real de 39.322 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) con adaptador LoRA r=128 |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables (LoRA) | 161 millones (r=128) |
| Longitud de contexto | 40.960 tokens (maximo de entrenamiento); 39.322 tokens medidos como mayor acierto |
| Tipos de cuantizacion | Q8_0 (unica publicada); no hay Q6 en esta etapa |
| Idiomas soportados | de, bs, en (entrenados); tags adicionales: hr, sr |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (inferencia); adaptador LoRA separado |
| Tamano del repo | 2,4 GB |
| Tamano del archivo GGUF | 639 MB |
| RAM estimada | ~1,5 GB |
| Modelo base | Qwen/Qwen3-0.6B (Apache-2.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 128 con 161 millones de parametros entrenables, distribuido en 15 etapas de entrenamiento. El autor describe un proceso de "trabajo de datos guiado por errores": por cada caso fallido se generaron ejemplos que cubren la capacidad subyacente (mantener el idioma, distinguir polaridad, seguir formato) en lugar de la pregunta exacta del examen. En la etapa 15 fue necesario reiniciar el entrenamiento con r=128 y tres epocas para alcanzar el 45/45.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de que se centra en preguntas de producto OpenAmer y en capacidades de seguimiento de instrucciones en aleman y bosnio. No se documenta uso de RLHF ni DPO. La innovacion tecnica destacable es metodologica: la separacion explicita entre un conjunto congelado de regresion (45 casos) y un conjunto fresco de evaluacion (20 casos) para detectar sobreajuste, practica poco habitual en ajustes finos pequenos.

## Capacidades

- Generacion de texto conversacional en aleman, bosnio e ingles, con tolerancia a texto sin diacriticos en bosnio.
- Respuestas a preguntas sobre el producto OpenAmer: instalacion, plataformas, costes, privacidad y licencia.
- Seguimiento estricto de formato: respuestas de una sola palabra, solo el numero, formatos acotados.
- Reconocimiento y mantenimiento del idioma de la pregunta.
- Diferenciacion de polaridad (respuestas afirmativas frente a negativas).
- Honestidad declarada ante preguntas cuya respuesta no conoce.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en los pesos del modelo. El autor separa explicitamente el modelo (estas pesos) del producto agente (OpenAmer Agent), que aporta 126 herramientas, interfaz de escritorio, entrada de voz y control de navegador.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de soporte de producto local: responder preguntas frecuentes sobre instalacion, plataformas compatibles, costes y privacidad de OpenAmer sin conexion a internet, aprovechando el entrenamiento especifico sobre ese dominio y su tamano reducido para ejecutarse en cualquier equipo.
- Despliegue en dispositivos de gama baja: el GGUF Q8_0 de 639 MB y ~1,5 GB de RAM permiten ejecutarlo en portatiles antiguos, Raspberry Pi de gama alta o telefonos mediante el userspace Debian que documenta el autor.
- Clasificacion y extraccion con formato fijo: tareas donde se requiere una respuesta de una sola palabra o solo un numero (etiquetado de sentimiento, extraccion de cifras, respuestas si/no), gracias a su entrenamiento en seguimiento de formato.
- Filtro o enrutador previo en un pipeline mayor: usar el modelo para decidir el idioma de una consulta o clasificarla antes de pasarla a un modelo mayor, reduciendo coste computacional en el primer salto.
- Demostracion educativa de ajuste fino con LoRA: el repositorio documenta el proceso completo (15 etapas, r=128, conjuntos de regresion y evaluacion fresca), lo que lo convierte en un caso de estudio reproducible para quienes aprenden tecnicas de fine-tuning.
- Asistente multilingue de bolsillo para aleman y bosnio: atender consultas breves en ambos idiomas en entornos sin conectividad, como ferias, oficinas de campo o zonas con red limitada.
- Base para experimentacion con adaptadores: al publicarse el adaptador LoRA por separado, se puede combinar con otras tecnicas o reentrenar sobre el para dominios especificos partiendo de un checkpoint ya alineado a instrucciones.

## Benchmarks y rendimiento

| Evaluacion | OpenAmer-Watch (etapa 24) | Etapa 9 (anterior) | Qwen3-0.6B sin entrenar |
|---|---|---|---|
| Preguntas de producto (45 casos congelados) | 45/45 (100,0 %) | 37/45 (82,2 %) | 23/45 (51,1 %) |
| Tareas generales (20 casos frescos, nunca vistos) | 12/20 (60 %) | 10/20 (50 %) | 13/20 (65 %) |
| Contexto: mayor acierto medido | 39.322 tokens (96 % de 40.960) | no disponible | no disponible |

El propio autor senala que en tareas generales el modelo queda un punto por debajo de la base sin entrenar (12 frente a 13 de 20), como coste del sobreajuste al dominio de producto. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con Q8_0 el archivo pesa 639 MB y el autor indica ~1,5 GB de RAM para inferencia en CPU.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM puede alojarlo; no se especifican modelos concretos (RTX 4090, A100, H100) porque el modelo esta pensado para ejecucion local en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada o integrada moderna, y en CPU sin aceleracion.
- Opciones de despliegue: Ollama (`ollama run amersacirovic/openamer-max-watch`), llama.cpp por ser formato GGUF, y cualquier runtime compatible con GGUF. El autor menciona compatibilidad con endpoints.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible. El autor remite a su pagina de "Geraetepass" para tiempos de respuesta medidos por dispositivo, pero no se incluyen valores en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| OpenAmer-Watch | 0,6B (596 M) | 40.960 | Apache-2.0 | GGUF Q8_0 | Ajuste de dominio para producto OpenAmer, aleman y bosnio |
| Qwen3-0.6B (base) | 0,6B | 32.768 (tipico en Qwen3) | Apache-2.0 | safetensors, GGUF | Modelo generalista multilingue |
| OpenAmer-Phone | 3,1B | no disponible | Apache-2.0 (presumible, misma familia) | GGUF | Siguiente escalon de la misma familia, 43/45 en el mismo conjunto |
| OpenAmer-Tab | 7,6B | no disponible | Apache-2.0 (presumible, misma familia) | GGUF | Escalon intermedio, 42/45 |

Dentro de la propia familia, el autor publica una tabla comparativa con tamanos de 0,6B a 32B y resultados de 41/45 a 45/45 en el conjunto de producto. No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste documentado al conjunto de 45 preguntas de producto: el propio autor reconoce que ese conjunto ya solo sirve como proteccion contra regresiones y que el rendimiento real se mide en el conjunto fresco, donde obtiene 12/20.
- Rendimiento general inferior a la base sin entrenar en tareas ajenas al dominio (12/20 frente a 13/20).
- Razonamiento multi-paso y matematicas limitados a numeros pequenos; el autor lo declara explicitamente.
- Conocimiento del mundo poco fiable por el tamano del modelo (0,6B).
- No apto para textos largos generados libremente.
- Cobertura idiomatica real limitada a aleman, bosnio e ingles; los tags incluyen croata y serbio, pero la model card solo garantiza los tres primeros en los pesos.
- Riesgo de alucinacion en preguntas fuera del dominio de producto o que requieran conocimiento factual actualizado.
- La model card incluye enlaces a descargas ejecutables de terceros (instalador .exe en GitHub) y a una pagina de donaciones; deben tratarse con cautela y verificarse antes de ejecutar.
- No se documentan sesgos especificos, pero al ser un ajuste sobre Qwen3-0.6B hereda los sesgos del modelo base y de los datos de ajuste.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad comercial del modelo esta acotada a su dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openamer-max/openamer-max-watch
- Adaptador LoRA: https://huggingface.co/openamer-max/openamer-max-watch-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Web del proyecto: https://openamer-max.github.io
- Pagina de compatibilidad por dispositivo: https://openamer-max.github.io/geraetepass/
- Pagina de Android: https://openamer-max.github.io/android.html
- Codigo fuente del agente: https://github.com/openamer-max/openamer
- Repositorio de modelos y documentacion: https://github.com/openamer-max/models
- Informe de medicion de contexto: https://github.com/openamer-max/models/blob/main/docs/KONTEXT-MESSUNG.md
- API de traduccion (138 idiomas): https://openamer-max-openamer-translate.hf.space/health
- Instalador Windows (verificar antes de ejecutar): https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
