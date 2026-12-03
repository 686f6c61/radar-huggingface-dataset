# opencsg/Agentic-27B-V2-W4A16-G32

## Resumen

OpenCSG Agentic-27B-V2-W4A16-G32 es una versión cuantizada en INT4 (esquema W4A16 con grupos de 32) del modelo base OpenCSG Agentic-27B-V2, un modelo orientado a tareas de agente, uso de herramientas y function calling. Lo desarrolla OpenCSG, iniciativa china de código abierto fundada en 2023 que mantiene la plataforma CSGHub y publica modelos bajo su propia licencia. El pipeline declarado es image-text-to-text, lo que indica que el modelo base admite entrada multimodal de imagen y texto, aunque la model card se centra en el comportamiento agentico.

El problema que resuelve esta variante es concreto: el modelo en BF16 ronda los 62 GB de pesos y exige al menos una GPU de 80 GB, mientras que esta build INT4 ocupa 20,6 GB y está pensada para GPUs NVIDIA Ampere o superiores con 26 GB de VRAM a 32K de contexto y 33 GB a 128K. Según el autor, mantiene un 96,9 % de coincidencia top-1 con la versión BF16, lo que la hace utilizable en hardware de consumo alto (RTX 4090 de 24 GB) y en tarjetas de datacenter de gama media.

La relevancia de la ficha está en su enfoque: el autor argumenta que los modelos de agente leen salidas de herramientas (ficheros, correo, bases de datos, repositorios) que son datos privados y a menudo no pueden salir de la máquina, de modo que la cuantización determina en cuántos equipos puede desplegarse el modelo. Con 27.781.427.952 parámetros reales en safetensors, la ventana de contexto nativa llega hasta 262.144 tokens según los comandos de despliegue incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5 segun tags; multimodal image-text-to-text) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (configuracion de despliegue); estimaciones de VRAM publicadas para 32K y 128K |
| Tipos de cuantizacion | Esta build: INT4 pesos (GPTQ, group size 32, W4A16). Serie completa: FP8, INT8, NVFP4, W4A16, W4AFP8, EXL3 3.0bpw y 2.5bpw, GGUF Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M |
| Idiomas soportados | zh, en |
| Licencia | opencsg-model-and-dataset-license (license: other); licencia comercial disponible previa solicitud |
| Formato de pesos | safetensors (compressed-tensors); la serie incluye tambien GGUF y EXL3 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags, que apuntan a la familia qwen3_5, y del pipeline image-text-to-text, que confirma capacidad multimodal de entrada. El modelo base Agentic-27B-V2 esta especializado en comportamiento de agente: la model card describe tareas de decenas a cientos de llamadas a herramientas por episodio, con unos 40 llamados de herramienta y unos 400.000 tokens leidos por problema en AutomationBench, y unos 35.000 tokens generados por problema en SWE-bench Pro.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica documentada es la cuantizacion: el autor publica 14 repositorios y 21 builds para NVIDIA (Ampere, Hopper, Blackwell y RTX 30/40/50), Huawei Ascend (Atlas A2/A3, 910B y 910C), Apple Silicon (M1-M5) y el ecosistema llama.cpp (Ollama, LM Studio, CPU y GPUs AMD/Intel). Esta build concreta usa GPTQ con grupos de 32 y preserva activaciones en 16 bits (W4A16). El despliegue recomendado en vLLM incluye decodificacion especulativa con MTP (multi-token prediction) y 3 tokens especulativos, ademas de parser de razonamiento qwen3 y parser de tool calls qwen3_xml.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Uso de herramientas y function calling, con parser dedicado qwen3_xml en vLLM y soporte de auto tool choice.
- Razonamiento agentico multi-paso: planificacion y ejecucion de cadenas largas de llamadas a herramientas.
- Modo de razonamiento con etiquetas think, gestionado mediante el reasoning parser qwen3.
- Ejecucion de tareas de ingenieria de software sobre repositorios (evaluado en SWE-bench Pro).
- Automatizacion de flujos de trabajo con herramientas externas (evaluado en AutomationBench).
- Decodificacion especulativa MTP para acelerar la generacion en vLLM.
- No se documentan en la informacion disponible capacidades de audio ni de salida de imagen.

## Casos de uso

- Agentes de automatizacion de oficina: el modelo puede encadenar decenas de llamadas a herramientas (correo, calendario, hojas de calculo) en un solo episodio, un escenario medido en AutomationBench con unos 40 llamados y 400.000 tokens leidos por tarea.
- Asistencia de ingenieria de software: con 262.144 tokens de contexto y soporte de tool calling, puede navegar repositorios, leer ficheros y proponer parches; el autor lo evalua en SWE-bench Pro con unos 35.000 tokens generados por problema.
- Despliegue privado en hardware de gama media: al ocupar 20,6 GB y requerir 26 GB de VRAM a 32K, cabe en una RTX 4090 o en tarjetas A100/A800, H20, L40S y Ascend 910B, lo que permite procesar datos internos sin salir de la red corporativa.
- Atencion al cliente con acceso a sistemas internos: el modelo puede consultar bases de datos y APIs de pedidos mediante function calling y mantener conversaciones multi-turno con contexto largo.
- Automatizacion en estaciones de trabajo Apple: las builds GGUF y EXL3 de la serie permiten ejecutar el modelo en Macs con memoria unificada mediante llama.cpp, Ollama o LM Studio, util para prototipado local.
- Pipelines de CI/CD con agentes de codigo: integrado en vLLM con parser de tool calls, puede recibir resultados de tests y herramientas de build y decidir la siguiente accion dentro de un bucle agentico.
- Procesamiento de documentos con imagen: al admitir entrada image-text-to-text, puede extraer informacion de capturas o documentos escaneados y encadenar esa extraccion con llamadas a herramientas.

## Benchmarks y rendimiento

La model card no publica puntuaciones absolutas de MMLU, HumanEval o GSM8K. Los datos disponibles son de fidelidad de cuantizacion y de esfuerzo por tarea:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 frente a BF16 (esta build W4A16-G32) | 96,9 % |
| Coincidencia top-1 FP8 (serie) | 97,5 % |
| Coincidencia top-1 Q8_0 (serie) | 99,3 % |
| Resultado en AutomationBench y SWE-bench Pro (W4A16) | aproximadamente igual a BF16 segun el autor |
| Llamadas a herramienta por problema en AutomationBench | aproximadamente 40 |
| Tokens leidos por problema en AutomationBench | aproximadamente 400.000 |
| Tokens generados por problema en SWE-bench Pro | aproximadamente 35.000 |

No se han publicado resultados absolutos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para esta build: 26 GB a 32K de contexto y 33 GB a 128K, segun el autor.
- GPUs de datacenter compatibles: NVIDIA Ampere en adelante (A100, A800, H20, L40S), Hopper y Blackwell; Huawei Ascend 910B y 910C mediante vLLM-Ascend.
- GPU de consumo: cabe en una RTX 4090 de 24 GB con contexto de 32K segun la tabla de seleccion del autor, aunque la estimacion de 26 GB para 32K queda por encima de los 24 GB fisicos y requiere ajustar el contexto o usar offload.
- Versiones menores de la serie para hardware limitado: EXL3-3.0bpw con 15,6 GB estimados, GGUF Q4_K_M con 19,1 GB estimados e IQ2_M con 13,1 GB estimados, esta ultima con 90,3 % de coincidencia top-1.
- Motores de inferencia: vLLM y SGLang para esta build; llama.cpp, Ollama y LM Studio para las builds GGUF; ExLlamaV3 y TabbyAPI para EXL3; vLLM-Ascend para Ascend.
- Aceleracion: decodificacion especulativa MTP con 3 tokens especulativos en vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| OpenCSG Agentic-27B-V2-W4A16-G32 | 27,8 B | hasta 262.144 | INT4 GPTQ grupo 32 | opencsg-model-and-dataset-license | 20,6 GB de pesos, 96,9 % top-1 frente a BF16 |
| OpenCSG Agentic-27B-V2 (BF16) | 27,8 B | hasta 262.144 | BF16 | opencsg-model-and-dataset-license | Referencia de calidad; requiere al menos 80 GB de VRAM |
| OpenCSG Agentic-27B-V2-GGUF (Q4_K_M) | 27,8 B | hasta 262.144 | GGUF Q4_K_M | opencsg-model-and-dataset-license | 19,1 GB estimados, 97,3 % top-1; compatible con Ollama y LM Studio |
| OpenCSG Agentic-27B-V2-FP8 | 27,8 B | hasta 262.144 | FP8 | opencsg-model-and-dataset-license | 97,5 % top-1; pensado para una unica GPU de 48 GB a 32K |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros fabricantes de tamano o tarea equivalente.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: la coincidencia top-1 del 96,9 % implica que aproximadamente 3 de cada 100 decisiones pueden diferir del modelo BF16, un efecto que se acumula en tareas agenticas de decenas de pasos.
- Riesgo de alucinacion en llamadas a herramientas: un nombre de funcion o un parametro incorrecto invalida el resto del episodio, segun la propia tabla de propagacion de errores del autor.
- Idiomas limitados a chino e ingles; no se documenta soporte de castellano.
- Licencia no estandar (opencsg-model-and-dataset-license) con clausulas propias; el uso comercial requiere solicitar autorizacion al correo indicado por el autor.
- Ausencia de benchmarks absolutos publicos de MMLU, HumanEval o GSM8K, lo que dificulta la comparacion objetiva con otros modelos.
- Dependencia de hardware NVIDIA Ampere o superior para esta build concreta; no funciona en GPUs anteriores ni en CPU sin recurrir a otras builds de la serie.
- La estimacion de 26 GB de VRAM para 32K supera la memoria de una RTX 4090 de 24 GB, por lo que en esa tarjeta puede requerir reducir el contexto o recurrir a las builds GGUF o EXL3.
- Modelo con muy pocas descargas (61) y sin likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-W4A16-G32
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG: https://huggingface.co/opencsg
- Licencia del modelo: https://huggingface.co/opencsg/Agentic-27B-V2-W4A16-G32/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: mailto:lorraineg@opencsg.com
- Coleccion en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion en OpenCSG: https://opencsg.com/collections/599
- Plataforma OpenCSG: https://opencsg.com/
- Organizacion en GitHub: https://github.com/OpenCSGs
- Paper referenciado en los tags (arXiv 2609.04098): https://arxiv.org/abs/2609.04098
