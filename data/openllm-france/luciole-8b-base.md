# OpenLLM-France/Luciole-8B-Base

## Resumen

Luciole-8B-Base es un modelo de lenguaje causal de 8.075 millones de parámetros desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a través del programa France 2030. Su entrenamiento se llevó a cabo en el supercomputador Jean Zay de GENCI, gestionado por IDRIS. Es un modelo base (solo preentrenamiento) pensado como primera pieza de una cadena de entrenamiento posterior que incluya ajuste por instrucciones, fine-tuning específico o alineamiento con preferencias humanas.

La característica técnica más destacable es su arquitectura híbrida Mamba-transformer (etiquetada como `nemotron_h` en Hugging Face), que combina capas de espacio de estados con atención clásica para reducir el coste computacional en secuencias largas. El modelo se entrenó con aproximadamente 5,1 billones de tokens (5.103.612.329.984 según la model card) y soporta una longitud de contexto de 131.072 tokens, lo que lo sitúa en la liga de los modelos de contexto largo.

Su relevancia actual radica en dos factores: por un lado, es una de las pocas iniciativas europeas que publica pesos, datos de entrenamiento y código bajo licencia Apache 2.0, lo que facilita la reproducibilidad y el uso comercial; por otro, su cobertura multilingüe incluye ocho idiomas principales (francés, inglés, italiano, alemán, español, portugués, neerlandés y árabe) más un subconjunto de lenguas regionales francesas y criollos, un perfil poco habitual en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-transformer (tipo `nemotron_h`), causal LM |
| Parámetros totales | 8.075.686.912 (8,08 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | 4-bit (mencionada en el código de ejemplo); no se detallan otras variantes en la información disponible |
| Idiomas soportados | fr, en, it, de, es, pt, nl, ar, más lenguas regionales francesas y criollos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` para la arquitectura híbrida) |

## Arquitectura y entrenamiento

Luciole-8B-Base emplea una arquitectura híbrida que combina capas Mamba (modelos de espacio de estados) con capas de atención transformer. Este diseño, identificado en Hugging Face con la etiqueta `nemotron_h`, busca mantener la calidad de un transformer clásico en tareas de modelado de lenguaje mientras reduce el coste de atención cuadrático en secuencias largas, lo que permite operar con ventanas de 131.072 tokens de forma más eficiente que un transformer puro de tamaño comparable. El repositorio incluye código personalizado (`custom_code`), por lo que es necesario confiar en la implementación del autor al cargar el modelo con `trust_remote_code`.

El entrenamiento consumió aproximadamente 5,1 billones de tokens y 1.216.796 pasos. La composición del dataset es marcadamente multilingüe: inglés (41,9 %), francés (30,4 %), alemán (3,8 %), español (3,5 %), italiano (1,9 %), portugués (1,3 %), neerlandés (1,0 %), árabe (0,5 %) y un 0,4 % de lenguas regionales francesas y criollos (euskera, bretón, catalán, corso, franco-provenzal, criollo guadalupeño, criollo guyanés, occitano, picardo, criollo de Reunión, criollo de Santa Lucía, seselwa, tahitiano y valón). Además, incluye un 1,7 % de datos paralelos, un 9,2 % de lenguajes de programación y un 3,5 % de datos matemáticos en inglés. No se menciona en la información disponible el uso de RLHF o DPO; de hecho, la model card indica explícitamente que es un modelo base sin alineamiento y recomienda aplicar instrucción y preferencias en fases posteriores.

## Capacidades

- Generación de texto autoregresiva y modelado de lenguaje causal en ocho idiomas principales.
- Cobertura destacada de francés e inglés, con presencia significativa de alemán, español, italiano, portugués, neerlandés y árabe.
- Soporte de lenguas regionales francesas y criollos, un nicho poco cubierto por modelos comerciales.
- Capacidad de contexto largo: ventana de 131.072 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Base para fine-tuning en tareas downstream multilingües.
- Capacidad incipiente de código por el 9,2 % de datos de programación, aunque la model card advierte que no está optimizado para generación de código.
- Capacidad incipiente de matemáticas por el 3,5 % de datos matemáticos en inglés.
- No incluye tool calling ni function calling de forma nativa (es un modelo base sin instrucción).
- No incluye modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Fine-tuning para atención al cliente en francés: el modelo puede ajustarse con instrucciones para gestionar conversaciones multi-turno con contexto largo (131.072 tokens), lo que permite mantener el historial completo de un cliente sin truncar y responder con coherencia en francés o inglés.
- Generación aumentada por recuperación (RAG) documental: su ventana de contexto permite inyectar decenas de documentos completos como contexto, útil para asistentes legales o administrativos que trabajan con expedientes extensos en francés.
- Modelo base para investigación en arquitecturas híbridas: al publicar pesos, datos y código de entrenamiento bajo Apache 2.0, sirve como referencia reproducible para estudiar el comportamiento de Mamba-transformer a escala de 8 B y 5 billones de tokens.
- Traducción y procesamiento multilingüe: el 1,7 % de datos paralelos y la cobertura de ocho idiomas permiten fine-tuning para traducción automática, especialmente en pares francés-inglés y lenguas europeas menos representadas.
- Preservación de lenguas regionales: su subconjunto de euskera, bretón, catalán, corso, occitano, picardo, valón y criollos permite fine-tuning para generación de contenido y normalización lingüística en estas lenguas, un caso difícil de cubrir con modelos comerciales.
- Preentrenamiento continuado para dominio especializado: equipos con corpus propios (sanitario, jurídico, industrial) pueden continuar el preentrenamiento sobre Luciole-8B-Base y luego aplicar instrucción, aprovechando que la licencia Apache 2.0 no impone restricciones de uso comercial.
- Generación de código asistida tras fine-tuning: aunque no está optimizado para código, el 9,2 % de datos de programación en el preentrenamiento permite ajustarlo para autocompletado o explicación de fragmentos en entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de evaluación y un informe técnico "coming soon", pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni otras pruebas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 16 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para contexto corto y bastante más para contexto largo.
- VRAM estimada en cuantización 4-bit: aproximadamente 4-5 GB para los pesos, lo que permite ejecución en GPUs de consumo con 8-12 GB, aunque con degradación de calidad y limitaciones de contexto.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 4-bit.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se usa cuantización 4-bit, según el propio ejemplo de la model card (`load_in_4bit=True`).
- Opciones de despliegue: `transformers` con `device_map="auto"` es el método documentado; al requerir `custom_code` para la arquitectura híbrida, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible y debe verificarse antes de producción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-8B-Base | 8,08 B | 131.072 | 8 principales + regionales | Apache 2.0 | Arquitectura híbrida Mamba-transformer, modelo base |
| Lucie-7B (OpenLLM-France) | 7 B | no disponible en la información | fr, en principalmente | Apache 2.0 | Modelo base francés del mismo consorcio, arquitectura transformer clásica |
| Mistral-7B-v0.1 | 7,2 B | 32.768 | en (principalmente) | Apache 2.0 | Transformer denso, referencia europea de 7 B |
| Llama-3.1-8B | 8,03 B | 131.072 | multilingüe amplio | Llama 3.1 Community License | Transformer denso, contexto largo, licencia con restricciones |

La comparación con Mistral-7B y Llama-3.1-8B es pertinente por tamaño y contexto; Luciole se diferencia por su arquitectura híbrida, su foco explícito en francés y lenguas regionales, y una licencia Apache 2.0 sin las restricciones de la licencia de Llama. No se dispone de cifras de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Es un modelo exclusivamente base: no está alineado ni ajustado por instrucciones, por lo que no debe usarse directamente en casos de uso finales sin fine-tuning previo.
- Sesgos derivados de los datos web y, en el caso del francés, de obras de dominio público antiguas que arrastran sesgos de otras épocas.
- Riesgo de generar contenido tóxico u ofensivo pese a los filtrados aplicados al dataset de entrenamiento; el filtrado es un proyecto en curso.
- Riesgo de alucinación inherente a los modelos de lenguaje preentrenados; se recomienda aplicar instrucción y preferencias (DPO, RLHF) antes de producción.
- Rendimiento inferior en idiomas distintos del francés y el inglés sin entrenamiento adicional.
- No optimizado para generación de código pese a incluir datos de programación.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el uso de `custom_code` implica ejecutar código del autor (`trust_remote_code=True`), lo que requiere auditoría de seguridad en entornos sensibles.
- La compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, TGI) no está confirmada y debe validarse antes de desplegar.
- El informe técnico aún no está publicado, lo que limita la verificación independiente de resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-Training-Dataset
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training
- Consorcio OpenLLM-France: https://openllm-france.fr/
- Labs de LINAGORA: https://labs.linagora.com/
- Dataset FineWeb 2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- GENCI: https://www.genci.fr/
- IDRIS: http://www.idris.fr/docs/idris/missions
