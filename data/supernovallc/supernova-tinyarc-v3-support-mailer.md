# Supernovallc/Supernova-TinyArc-V3-Support-Mailer

## Resumen

Supernova TinyArc V3.0 — Support Mailer es un modelo de lenguaje de generacion de texto de tamano muy reducido (9.506.048 parametros) desarrollado por Supernova AI and Software Foundations. Se trata de un ajuste fino supervisado continuado sobre el checkpoint Support Mailer V1, orientado a la generacion de borradores de correos de atencion al cliente condicionados por documentos de politica que se insertan directamente en el prompt. El modelo es de tipo transformer decoder-only con 6 capas, hidden size de 256, 8 cabezas de atencion y embeddings atados, con un vocabulario de 16.000 tokens y una longitud de contexto maxima de 512 tokens.

La relevancia de esta ficha es acotada: se trata de una publicacion experimental, sin descargas ni interacciones en el momento de la consulta, y el propio autor advierte de que no es apta para produccion. El modelo sirve como banco de pruebas para investigacion sobre modelos de lenguaje pequenos y prompting condicionado por documentos en un dominio muy concreto (correo de soporte). Su interes tecnico esta en el regimen de entrenamiento (13.500 ejemplos sinteticos, 3 epocas, 1.266 pasos de optimizador) y en las metricas declaradas de ajuste, no en su calidad semantica.

No debe confundirse el rendimiento de ajuste (perdida de test de 0,029648 y precision de token de 99,92% en prediccion teacher-forced sobre ejemplos sinteticos) con correccion semantica o utilidad real en atencion al cliente. El autor senala explicitamente que el modelo puede introducir hechos no presentes en las politicas suministradas y que no ha demostrado un anclaje fiable a documentos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (6 capas, 8 cabezas de atencion, hidden size 256, intermediate size 832, embeddings atados, RoPE theta 10.000) |
| Parametros totales | 9.506.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint PyTorch `checkpoints/best.pt`) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 segun los metadatos de Hugging Face; la model card indica que no se declara licencia en la release y que no debe asumirse redistribucion ni uso comercial hasta confirmacion del proyecto |
| Formato de pesos | PyTorch (`.pt`); no se publican safetensors ni GGUF |

Otros datos tecnicos declarados: vocabulario de 16.000 tokens, tamano del repositorio de 0,1 GB, pipeline `text-generation`, modelo base `Supernovallc/Supernova-TinyArc-Support-Mailer` (V1).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 6 capas con 8 cabezas de atencion, hidden size de 256 e intermediate size de 832, con embeddings atados y RoPE con theta de 10.000. El vocabulario es de 16.000 tokens y la ventana de contexto maxima es de 512 tokens, lo que limita tanto la longitud de la pregunta del cliente como la de las politicas que se insertan en el prompt. No hay innovaciones destacables declaradas: no se mencionan atencion lineal, decodificacion especulativa ni mecanismos hibridos.

El entrenamiento consistio en un ajuste fino supervisado continuado desde el mejor checkpoint de Support Mailer V1, con 13.500 ejemplos de entrenamiento, 750 de validacion y 750 de test, durante 3 epocas y 1.266 pasos de optimizador. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. Las politicas sinteticas de entrenamiento no corresponden a politicas reales de ninguna empresa. Las metricas declaradas (perdida de test 0,029648 y precision de token 99,92%) son teacher-forced sobre ejemplos sinteticos y no miden correccion semantica.

## Capacidades

- Generacion de texto en ingles orientada a borradores de correos de atencion al cliente.
- Generacion condicionada por documentos: acepta preguntas de clientes y pasajes de politica directamente en el prompt de entrada.
- Formato de salida de correo de soporte (borrador), no de respuesta conversacional general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. No se mencionan etiquetas think en la model card.
- Ventana de contexto de 512 tokens, suficiente solo para documentos de politica muy breves.

## Casos de uso

- Investigacion sobre modelos de lenguaje pequenos: el modelo sirve como banco de pruebas controlado (9,5 M de parametros, 6 capas) para estudiar efectos de ajuste fino continuado y de prompting condicionado por documentos con recursos minimos.
- Experimentacion con generacion condicionada por documentos: permite medir hasta que punto un modelo diminuto con contexto de 512 tokens retiene o distorsiona hechos de un pasaje de politica insertado en el prompt, precisamente el fallo que el autor documenta.
- Generacion de borradores de correo en entornos de laboratorio: util para prototipar interfaces de redaccion asistida donde un humano revisa y corrige cada borrador antes de enviarlo.
- Evaluacion de tecnicas de anclaje (grounding): al ser un modelo que falla de forma conocida en el anclaje a documentos cortos, es un caso de estudio para comparar metodos de mitigacion de alucinacion en modelos pequenos.
- Docencia y demostraciones: por su tamano (repositorio de 0,1 GB) se puede cargar en cualquier maquina para explicar el ciclo completo de ajuste fino supervisado y evaluacion teacher-forced.
- Pruebas de pipeline de inferencia en PyTorch: sirve para validar integraciones de carga de checkpoints `.pt`, tokenizador propio (`tokenizer/tokenizer.json`) y generacion de texto antes de escalar a modelos mayores.

En ningun caso debe usarse para decisiones reales de atencion al cliente sin revision humana, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas declaradas son de ajuste sobre el conjunto de test sintetico:

| Metrica | Valor | Nota |
|---|---|---|
| Perdida de test (teacher-forced) | 0,029648 | Sobre 750 ejemplos sinteticos |
| Precision de token de test | 99,92% | Prediccion de token, no correccion semantica |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (9,5 M de parametros, aproximadamente 38 MB en fp32); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 4090, RTX 3060 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con suficiente memoria para el runtime de PyTorch, y tambien en CPU.
- Opciones de despliegue: carga directa en PyTorch con `checkpoints/best.pt` y `src/model.py`; no se publican pesos en formatos compatibles con vLLM, llama.cpp, Ollama o TGI (no hay safetensors ni GGUF).
- Latencia y throughput estimados: no disponible. Por el tamano del modelo y el contexto de 512 tokens, la latencia sera muy baja en GPU y aceptable en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables para este modelo, y su naturaleza experimental y de dominio muy especifico dificulta una comparacion directa. A modo orientativo de categoria (modelos de lenguaje muy pequenos para generacion de texto):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supernova TinyArc V3.0 Support Mailer | 9,5 M | 512 | apache-2.0 en metadatos; sin declarar en la model card | Hugging Face, solo checkpoint `.pt` |
| Modelos de la familia TinyLlama | aproximadamente 1,1 B | 2.048 | Apache 2.0 | Hugging Face, multiples formatos |
| Modelos tipo SmolLM (variantes pequenas) | cientos de millones | variable | variable | Hugging Face, multiples formatos |

Los datos de los modelos alternativos no proceden de la informacion proporcionada y deben verificarse en sus respectivas fichas; no se incluyen metricas comparativas porque no hay benchmarks publicados de este modelo.

## Limitaciones y advertencias

- No es apto para produccion: el autor lo declara experimental y no verificado para decisiones reales de atencion al cliente.
- Alucinacion documentada: puede generar correos plausibles introduciendo hechos no presentes en los pasajes de politica suministrados; no ha demostrado anclaje fiable a documentos cortos.
- No garantiza el cumplimiento de las politicas insertadas en el prompt.
- Las politicas sinteticas de entrenamiento no son politicas reales de ninguna empresa.
- Requiere revision humana obligatoria antes de usar cualquier correo generado.
- Contexto muy limitado (512 tokens), lo que restringe la longitud de las politicas y de las conversaciones que puede procesar.
- Solo ingles; sin capacidades multilingues declaradas.
- Ambiguedad de licencia: los metadatos indican apache-2.0, pero la model card afirma que no se declara licencia y advierte de no asumir redistribucion ni uso comercial hasta confirmacion del proyecto. Conviene tratar el uso comercial como no autorizado hasta aclararlo.
- Sin datos de sesgos conocidos, pero al ser un modelo entrenado sobre datos sinteticos de dominio acotado, su comportamiento fuera de ese dominio es impredecible.
- No se publican pesos en formatos estandar (safetensors, GGUF), lo que complica el despliegue con herramientas habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/Supernova-TinyArc-V3-Support-Mailer
- Modelo base (V1): https://huggingface.co/Supernovallc/Supernova-TinyArc-Support-Mailer

No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
