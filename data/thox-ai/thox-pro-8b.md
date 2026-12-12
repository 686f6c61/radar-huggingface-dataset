# Thox-ai/thox-pro-8b

## Resumen

thox-pro-8b es una distribución y configuración del modelo Ministral-3-8B-Instruct-2512 de Mistral AI, publicada por Thox-ai bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero: THOX no ha modificado los pesos, que según la propia model card son byte-idénticos al artefacto original de Mistral (verificado por SHA-256). El valor añadido de THOX reside en la capa de configuración, empaquetado y documentación orientada a inferencia local en un único dispositivo.

El modelo está pensado para trabajo profesional con entrada de texto e imagen (documentos, gráficos y diagramas), con una ventana de contexto declarada de 256.000 tokens y soporte de más de 32 idiomas según el registro del modelo base. La build ejecutable se distribuye como GGUF cuantizado en Q4_K_M a través de Ollama, con un tamaño de listado de 6,0 GB, lo que lo sitúa en el rango de equipos de consumo.

Es relevante para desarrolladores que necesitan un modelo multimodal de 8B parámetros desplegable íntegramente en local, sin dependencia de API externa, y que valoran una licencia permisiva. Conviene señalar que el repositorio de Hugging Face es únicamente la página de la model card y el registro de empaquetado; los pesos ejecutables se sirven desde Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), según modelo base Ministral-3-8B-Instruct-2512; detalles internos no disponibles |
| Parametros totales | 8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) en la build servida; otras cuantizaciones no disponibles |
| Idiomas soportados | 32+ idiomas según el registro del modelo base; la model card lista inglés (en) como idioma declarado |
| Licencia | Apache 2.0 (pesos, sujetos a los términos del modelo base) |
| Formato de pesos | GGUF (build de Ollama); el repositorio HF no contiene pesos, solo la model card y una imagen |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Ministral-3-8B-Instruct-2512 de Mistral AI, un transformer multimodal que acepta texto e imagen (hasta 5 imágenes por petición según la model card) y que, según el registro del modelo base, soporta más de 32 idiomas. La información proporcionada no detalla la composición interna de capas, el número de tokens de entrenamiento ni las técnicas de alineación empleadas (RLHF, DPO u otras); esos datos corresponden a la documentación de Mistral y no se recogen en esta ficha.

THOX no realizó entrenamiento alguno sobre los pesos. Su aportación se limita a la configuración de runtime, el empaquetado para Ollama, la documentación y el diseño de la capa de clustering MeshStack/MagStack, que es tecnología separada de esta descarga y no forma parte del modelo en sí. La build servida está cuantizada en Q4_K_M, no en precisión completa, tal como aclara la propia model card en su aviso de corrección.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base instruct.
- Comprensión de imágenes: documentos, gráficos y diagramas, con hasta 5 imágenes por petición.
- Capacidades multilingües: 32+ idiomas según el registro del modelo base.
- Instrucción y seguimiento de instrucciones en formato chat (modelo -Instruct).
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Modo thinking explícito, audio u otras modalidades: no disponibles.

## Casos de uso

- Análisis de documentos profesionales en local: el modelo acepta imágenes de documentos y texto, lo que permite extraer y resumir información de facturas, contratos o informes sin que los datos salgan del dispositivo.
- Interpretación de gráficos y diagramas: útil para equipos de análisis que necesitan describir o razonar sobre capturas de paneles, diagramas de arquitectura o gráficas estadísticas.
- Asistencia multilingüe para equipos distribuidos: con 32+ idiomas según el modelo base, puede redactar y traducir comunicaciones internas manteniendo la confidencialidad.
- Flujos con requisitos de privacidad: al ejecutarse íntegramente en local mediante Ollama, encaja en entornos donde los datos no pueden enviarse a APIs externas, siempre que el despliegue cumpla las obligaciones normativas propias del usuario.
- Procesamiento por lotes en un único equipo: la cuantización Q4_K_M de 6,0 GB permite ejecutar el modelo en estaciones de trabajo con GPU de consumo para tareas de clasificación y resumen de documentos.
- Prototipado rápido de aplicaciones multimodales: la instalación con `ollama pull` y `ollama run` reduce la fricción para validar ideas antes de invertir en infraestructura mayor.
- Base para despliegues en equipo: THOX ofrece una variante orientada a servicio multi-dispositivo (Cluster Swift) con los mismos pesos, útil si se necesita escalar la misma configuración a varios nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna cifra de benchmark, throughput, latencia, concurrencia, disponibilidad ni ahorro de costes para esta release, y que la evaluación independiente de THOX está pendiente.

## Requisitos de hardware

- VRAM estimada: la build Q4_K_M ocupa 6,0 GB en el listado de Ollama; se recomienda al menos 8 GB de VRAM para dejar margen al contexto y a las imágenes.
- GPU recomendadas: no especificadas por el autor. Por tamaño de cuantización, resulta viable en GPU de consumo con 8-12 GB (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, en principio, con la cuantización Q4_K_M y suficiente VRAM; el contexto de 256.000 tokens incrementa notablemente el consumo de memoria KV cache y puede requerir GPUs de mayor capacidad si se usa la ventana completa.
- Opciones de despliegue: Ollama es el canal oficial de la build (`ollama pull Thox-ai/thox-pro-8b`). Al ser GGUF, es compatible con llama.cpp y otros runtimes que acepten este formato; otros motores (vLLM, TGI) no están documentados para esta distribución.
- Latencia y throughput: no disponibles; el autor no publica cifras para esta release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-pro-8b | 8B | 256.000 tokens | Texto e imagen | Apache 2.0 | Ollama (GGUF Q4_K_M); repo HF solo como model card |
| Ministral-3-8B-Instruct-2512 (Mistral AI) | 8B | 256.000 tokens (según esta ficha) | Texto e imagen | Términos del modelo base | Distribución oficial de Mistral |
| thox-cluster-swift | 8B (mismos pesos, SHA-256 idéntico) | 256.000 tokens | Texto e imagen | Apache 2.0 | Ollama; orientado a servicio multi-dispositivo |

La comparación con otras familias de modelos de 8B multimodales no está disponible en la información proporcionada, por lo que no se incluyen datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: los pesos son idénticos a los de Ministral-3-8B-Instruct-2512 y cualquier limitación del modelo base se hereda íntegramente.
- La model card corrige afirmaciones anteriores: no hay certificación HIPAA, SOC 2 ni FERPA asociada al modelo; un despliegue local puede ser un componente de un sistema conforme, pero THOX no certifica nada al respecto.
- La build servida es Q4_K_M, no precisión completa; la cuantización puede degradar ligeramente la calidad frente a los pesos originales.
- No se han publicado benchmarks, latencia ni throughput; la evaluación independiente está pendiente, lo que dificulta comparar su rendimiento real.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta distribución.
- El campo de idiomas del repositorio declara únicamente inglés, aunque la model card afirma 32+ idiomas según el modelo base; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- El repositorio de Hugging Face no contiene los pesos (tamaño 0,0 GB); quien espere descargar safetensors desde HF no los encontrará, debe usar Ollama.
- Uso comercial permitido por Apache 2.0, sujeto a los términos del modelo base de Mistral; conviene revisar dichos términos antes de un despliegue comercial.
- La tecnología MeshStack se describe como objeto de solicitudes de patente en preparación y es independiente de esta descarga; no forma parte del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-pro-8b
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Ollama: https://ollama.com/Thox-ai/thox-pro-8b
- Sitio de THOX: https://thox.ai
