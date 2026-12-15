# OpenVINO/Mistral-7B-Instruct-v0.2-int4-cw-ov

## Resumen

OpenVINO/Mistral-7B-Instruct-v0.2-int4-cw-ov es la conversion a formato OpenVINO IR del modelo Mistral-7B-Instruct-v0.2 de Mistral AI, realizada por el equipo de OpenVINO (Intel). Se trata de un transformer decoder-only de 7.000 millones de parametros con compresion de pesos INT4 simetrica channel-wise (ratio 1.0), pensada para ejecutar inferencia sobre la NPU integrada en los procesadores Intel Core Ultra.

El modelo resuelve el problema de desplegar un LLM de 7B en hardware cliente sin GPU dedicada: al comprimir los pesos a 4 bits y empaquetarlos en IR de OpenVINO, la inferencia se delega a la NPU de las plataformas Intel Core Ultra Series 1, 200V y Series 3, reduciendo el consumo energetico frente a CPU o GPU. Es relevante porque permite ejecutar un asistente conversacional de calidad razonable en portatiles y mini-PC con NPU, un segmento en crecimiento dentro del ecosistema de IA local.

Al estar basado en Mistral-7B-Instruct-v0.2, hereda la arquitectura, la ventana de contexto de 32.768 tokens y la licencia Apache 2.0 del modelo original. El repositorio ocupa 7,5 GB e incluye los artefactos OpenVINO necesarios para la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.2) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base) |
| Tipos de cuantizacion | INT4 simetrica channel-wise (INT4_SYM_CW), ratio 1.0 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base soporta principalmente ingles y otros idiomas europeos) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

El modelo es una conversion del Mistral-7B-Instruct-v0.2 original de Mistral AI, un transformer decoder-only de 7B parametros con atencion por ventanas deslizantes (sliding window attention) y RoPE, entrenado sobre datos mayoritariamente en ingles y con ajuste por instrucciones. La model card de esta version no aporta detalles adicionales sobre el entrenamiento del modelo base; toda la informacion de arquitectura y datos de entrenamiento debe consultarse en la model card de Mistral AI.

La innovacion tecnica de esta ficha concreta es la compresion de pesos mediante `nncf.compress_weights` en modo INT4_SYM_CW con ratio 1.0, que reduce el peso del modelo a 4 bits por parametro de forma simetrica y por canal. El resultado es un modelo en formato OpenVINO IR optimizado para ejecutarse con OpenVINO GenAI sobre la NPU de Intel Core Ultra, con requisito de runtime OpenVINO 2026.5.1 o superior y, en Windows, driver NPU de Intel 32.0.100.4023 o superior.

## Capacidades

- Generacion de texto conversacional en modo instruct (chat multi-turno con plantilla de Mistral).
- Razonamiento basico, resolucion de problemas y matematicas de complejidad media.
- Generacion y explicacion de codigo en lenguajes habituales (Python, JavaScript, C++, etc.).
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para documentos extensos.
- Capacidades multilingues limitadas: el modelo base esta optimizado para ingles, con soporte razonable de otros idiomas europeos.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- No hay evidencia en la informacion proporcionada de soporte nativo de tool calling o function calling; el modelo base v0.2 no lo documenta de forma especifica.

## Casos de uso

- Asistente local en portatiles Intel Core Ultra: el modelo se ejecuta en la NPU integrada mediante OpenVINO GenAI, permitiendo un chatbot privado sin conexion a internet y con bajo consumo energetico.
- Procesamiento de documentos largos en cliente: gracias a la ventana de 32.768 tokens, se pueden resumir contratos, informes o articulos extensos sin dividir el texto.
- Generacion de codigo en estaciones de trabajo sin GPU: el modelo puede actuar como copiloto local en editores, aprovechando la NPU para no bloquear la CPU durante la generacion.
- Atencion al cliente automatizada en entornos de borde: conversaciones multi-turno con contexto moderado desplegadas en mini-PC con Core Ultra, sin depender de la nube.
- Educacion y tutoria: explicaciones paso a paso de conceptos tecnicos o academicos en un dispositivo personal, con privacidad de los datos del usuario.
- Prototipado rapido de aplicaciones de IA generativa: al ser un formato OpenVINO IR, permite validar pipelines con `openvino_genai.LLMPipeline` en pocas lineas de codigo antes de escalar a otros backends.
- Traduccion y reescritura de textos en ingles: el modelo base rinde bien en tareas de parafraseo y traduccion entre ingles y otros idiomas europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de latencia o throughput en NPU.

## Requisitos de hardware

- VRAM/RAM estimada: al estar cuantizado a INT4 con ratio 1.0, el peso de los pesos ronda los 3,5-4 GB; el repositorio completo ocupa 7,5 GB. La ejecucion en NPU requiere memoria compartida del sistema, por lo que se recomienda al menos 16 GB de RAM en el equipo.
- GPU recomendadas: no aplica como requisito principal; el modelo esta optimizado para NPU. Puede ejecutarse tambien en CPU y GPU Intel con OpenVINO, pero el objetivo declarado es la NPU.
- Plataformas NPU soportadas: Intel Core Ultra Series 1, Intel Core Ultra 200V e Intel Core Ultra Series 3.
- Cabe en hardware cliente (portatiles y mini-PC con Core Ultra), no requiere GPU dedicada.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline`) con dispositivo `NPU`; runtime OpenVINO 2026.5.1 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Optimizado para |
|---|---|---|---|---|---|
| OpenVINO/Mistral-7B-Instruct-v0.2-int4-cw-ov | 7B | 32.768 | OpenVINO IR INT4 | Apache 2.0 | NPU Intel Core Ultra |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32.768 | safetensors (BF16/FP16) | Apache 2.0 | GPU/CPU genericos |
| Mistral-7B-Instruct-v0.2 en GGUF (comunidad) | 7B | 32.768 | GGUF (Q4_K_M, etc.) | Apache 2.0 | CPU/GPU via llama.cpp |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | safetensors | Apache 2.0 | GPU/CPU genericos, con soporte de tool calling |

La diferencia clave frente a las alternativas es el formato y el backend: esta version solo es directamente utilizable con OpenVINO y esta afinada para NPU, mientras que las otras se despliegan con llama.cpp, vLLM o transformers.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Mistral-7B-Instruct-v0.2, no documentados en esta ficha.
- Riesgo de alucinacion: presente como en cualquier LLM de 7B; no se han publicado evaluaciones especificas para esta version cuantizada.
- La cuantizacion INT4 puede degradar ligeramente la calidad frente al modelo en BF16/FP16, especialmente en tareas de razonamiento y codigo.
- Limitaciones de idioma: el modelo base esta orientado al ingles; el rendimiento en castellano es inferior y no esta documentado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original de Mistral AI para condiciones adicionales.
- Dependencia de plataforma: requiere runtime OpenVINO 2026.5.1 o superior y, en Windows, driver NPU 32.0.100.4023 o superior; el comportamiento puede variar segun la configuracion de runtime, plataforma y driver.
- No es un formato portable a otros backends sin reconversion; no se puede cargar directamente con llama.cpp, vLLM u Ollama.
- El pipeline no esta declarado en la informacion de Hugging Face ("no disponible"), lo que puede afectar a la integracion automatica con algunas herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Mistral-7B-Instruct-v0.2-int4-cw-ov
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Documentacion de OpenVINO IR: https://docs.openvino.ai/2024/documentation/openvino-ir-format.html
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2025/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Repositorio OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai/blob/master/src/README.md
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
