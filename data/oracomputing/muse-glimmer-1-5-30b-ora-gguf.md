# oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Ora-GGUF es una cuantizacion en formato GGUF de Muse-Glimmer-1.5-30B, un modelo multimodal (image-text-to-text) de ~27,9B parametros desarrollado por meta-models y cuantizado por Ora Computing para su uso con llama.cpp. Esta pensado para reducir drasticamente el tamano del modelo, pasando de los 55,71 GB del original en BF16 a tan solo 8,88-10,74 GB segun la cuantizacion, manteniendo practicamente intacta la precision.

El modelo hereda capacidades de razonamiento, generacion de codigo, matematicas y uso de herramientas (tool calling) de su modelo base, y esta etiquetado para pipelines de image-text-to-text, lo que indica soporte de entrada visual junto con texto. Esta publicado en el Hub con licencia Apache 2.0, acumula mas de 100.000 descargas y dispone de dos variantes cuantizadas: 3.1bpw (10,74 GB) y 2.5bpw v2 (8,88 GB).

Su relevancia actual reside en que permite ejecutar un modelo multimodal de gran tamano en hardware de consumo, con una retencion de precision reportada del 98,9-100,1% respecto al modelo original. Los datos de arquitectura, contexto y entrenamiento no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 27.854.794.240 (~27,9B, segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF a 3.08 bits por peso (3.1bpw) y 2.55 bits por peso (2.5bpw v2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en los datos proporcionados. Por el pipeline tag (image-text-to-text) y la mencion a un codificador visual en un archivo separado, se trata de un modelo multimodal que procesa texto e imagenes. El repo cuantizado contiene unicamente los pesos del modelo de lenguaje (27,9B parametros); el codificador visual no esta incluido en este repositorio.

Respecto al cuantizado, Ora Computing aplica esquemas de cuantizacion de precision muy baja (2.5-3.1 bits por peso). La variante 3.1bpw reporta una retencion media del 100,1% sobre los ocho benchmarks evaluados y la 2.5bpw v2 reporta un 98,9%, lo que se presenta como una reduccion de hasta 6x en tamano respecto al BF16 sin perdida significativa de precision. No se detallan los datos de entrenamiento, composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multiturno en modo conversacional.
- Razonamiento y resolucion de problemas matematicos (evaluado en AIME26 con 95,4-97,5%).
- Generacion de codigo (MBPP+ 92,1-94,2%; LiveCodeBench v6 ~90%).
- Uso de herramientas y function calling (evaluado en BFCL single-turn y multi-turn, y tau2-bench retail).
- Flujos agenticos de largo horizonte, como coding agentico (Terminal-Bench 2.1: 74,2%; DeepSWE v1.1: 68,1%, segun la model card).
- Procesamiento de imagenes y texto (pipeline image-text-to-text; requiere el codificador visual separado).
- Seguimiento de instrucciones detalladas (IFEval 91,1%).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con tool calling, respaldado por su buen resultado en tau2-bench retail (83,6-85,3%) y BFCL, integrándose en sistemas de soporte con inventario o gestion de pedidos.
- Asistentes de codigo en producción: con MBPP+ de ~94% y LiveCodeBench v6 cercano al 90%, puede generar y revisar codigo integrandose en pipelines de CI/CD mediante function calling.
- Agentes de programacion de largo horizonte: sus resultados en Terminal-Bench 2.1 (74,2%) y DeepSWE v1.1 (68,1%) lo hacen apto para tareas agenticas multi-paso en entornos de terminal y repositorios.
- Asistencia matematica y cientifica: AIME26 (95,4-97,5%) y GPQA Diamond (86,9-88,5%) lo capacitan para resolucion de problemas complejos y preguntas de dominio cientifico.
- Automatizacion de flujos con herramientas: BFCL single-turn (78,7-78,9%) y multi-turn (hasta 63,8%) permiten construir agentes que invocan APIs y encadenan llamadas.
- Despliegue local en hardware de consumo: al ocupar 8,88-10,74 GB en GGUF, puede ejecutarse con llama.cpp en GPUs de gama consumer para prototipos, demos o procesamiento con privacidad local.

## Benchmarks y rendimiento

Tabla comparativa proporcionada por el autor (porcentajes; mayor es mejor):

| Benchmark | Original (BF16) | Unsloth UD-IQ2_XXS | ISTA GSQ-RCO IQ2_XS | 3.1bpw | 2.5bpw (v2) |
|---|---|---|---|---|---|
| Tamano | 55,71 GB | 10,74 GB | 10,99 GB | 10,74 GB | 8,88 GB |
| IFEval (prompt-level strict) | 89,5 | 90,4 | 88,5 | 91,1 | 91,1 |
| MBPP+ (pass@1) | 94,2 | 92,6 | 90,7 | 94,2 | 92,1 |
| AIME26 (avg@8) | 97,9 | 97,1 | 94,2 | 97,5 | 95,4 |
| GPQA Diamond (avg@8) | 90,1 | 89,7 | 87,3 | 88,5 | 86,9 |
| LiveCodeBench v6 (avg@4) | 89,6 | 90,4 | 88,7 | 90,1 | 90,0 |
| tau2-bench retail (avg@4) | 86,8 | 84,4 | 84,0 | 85,3 | 83,6 |
| BFCL single-turn | 79,1 | 79,7 | 77,4 | 78,7 | 78,9 |
| BFCL multi-turn | 62,1 | 60,1 | 62,4 | 63,8 | no disponible (truncado en la fuente) |

Retencion media de precision: 100,1% (3.1bpw) y 98,9% (2.5bpw v2). La model card indica ademas Terminal-Bench 2.1 (74,2%) y DeepSWE v1.1 (68,1%) para la variante 2.5bpw v2.

## Requisitos de hardware

- VRAM estimada para inferencia: ~10,7 GB para la 3.1bpw y ~8,9 GB para la 2.5bpw v2, mas memoria para el contexto (no disponible) y el codificador visual externo.
- GPU recomendadas: no disponibles de forma explicita; por tamano, GPUs con al menos 12-16 GB de VRAM pueden alojar la 3.1bpw, y 10-12 GB la 2.5bpw v2.
- Cabe en GPU consumer: si, en modelos como RTX 4070/4080/4090 o equivalentes de 12-24 GB segun cuantizacion y longitud de contexto.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); otros backends compatibles con GGUF no se detallan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Ora 3.1bpw | Ora 2.5bpw (v2) | Unsloth UD-IQ2_XXS | ISTA GSQ-RCO IQ2_XS |
|---|---|---|---|---|
| Tamano | 10,74 GB | 8,88 GB | 10,74 GB | 10,99 GB |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible | no disponible |
| Retencion media | 100,1% | 98,9% | no disponible | no disponible |

Comparativa de cuantizaciones del mismo modelo base; los datos de licencia y retencion de los modelos de Unsloth e ISTA-DASLab no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos generativos; no hay evaluacion especifica de hallucination en los datos disponibles.
- Idiomas soportados: no disponibles, no se puede afirmar cobertura multilingue.
- Longitud de contexto: no disponible; el consumo de VRAM real dependera del contexto configurado.
- El codificador visual no esta incluido en este repo: para tareas image-text-to-text debe obtenerse por separado del modelo base.
- La retencion superior al 100% se indica en la model card como ruido, no como mejora real sobre el original.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial segun la etiqueta de licencia.
- En la tabla de benchmarks la fila BFCL multi-turn de la variante 2.5bpw v2 aparece truncada en la fuente; no se confirma su valor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion comparable (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Cuantizacion comparable (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto de Ora Computing: https://www.oracomputing.com/en/contact
