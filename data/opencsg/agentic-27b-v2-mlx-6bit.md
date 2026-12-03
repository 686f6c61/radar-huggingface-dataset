# opencsg/Agentic-27B-V2-MLX-6bit

## Resumen

OpenCSG Agentic-27B-V2-MLX-6bit es una cuantizacion en 6 bits con MLX del modelo Agentic-27B-V2, desarrollado por OpenCSG (开放传神), una iniciativa china de codigo abierto fundada en 2023 que mantiene la plataforma CSGHub. El modelo base es un transformer multimodal (pipeline image-text-to-text) de 27.356.728.560 parametros, orientado especificamente a tareas de agente: uso de herramientas, function calling y razonamiento multi-paso. Esta variante concreta esta pensada para ejecutarse en Apple Silicon (M1-M5) mediante mlx-lm, mlx-vlm o LM Studio.

La relevancia del modelo reside en su enfoque: frente a los modelos conversacionales, un modelo de agente lee los resultados devueltos por herramientas (ficheros locales, correo, consultas a bases de datos, respuestas de API internas), datos que a menudo no pueden salir de la maquina o de la red corporativa. Por eso OpenCSG publica una familia de 14 repositorios y 21 builds que cubren NVIDIA (Ampere, Hopper, Blackwell y RTX 30/40/50), Huawei Ascend (910B, 910C), Apple Silicon y el ecosistema llama.cpp, reduciendo el peso de 62 GB en BF16 a 13 GB en las variantes mas agresivas.

Esta version MLX-6bit ocupa 22,8 GB en disco y, segun la model card, requiere unos 24 GB de memoria unificada para 32K de contexto y unos 30 GB para 128K. La licencia es la OpenCSG Model and Dataset License, con posibilidad de licencia comercial a traves del correo indicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); tag de familia qwen3_5 / qwen3.8 |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens recomendados en esta build; hasta 262.144 en configuraciones con VRAM suficiente (segun model card) |
| Tipos de cuantizacion | MLX 6-bit (esta build); la familia incluye FP8, INT8, NVFP4, W4A16, W4AFP8, EXL3 2.5/3.0 bpw y GGUF Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M |
| Idiomas soportados | chino (zh) e ingles (en); el campo de idiomas de la model card solo declara zh y en |
| Licencia | OpenCSG Model and Dataset License (license: other); licencia comercial disponible |
| Formato de pesos | safetensors (MLX); la familia incluye tambien GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un transformer multimodal con pipeline image-text-to-text y que los tags lo asocian a la familia qwen3_5 / qwen3.8. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se indica si emplea mezcla de expertos, atencion lineal u otra innovacion de eficiencia.

Lo que si documenta el autor es el proceso de cuantizacion, que constituye la innovacion principal de esta familia. OpenCSG argumenta que la cuantizacion de un modelo de agente no puede evaluarse solo con perplejidad o con bancos de preguntas generales: un agente encadena decenas o cientos de decisiones por tarea (unas 40 llamadas a herramientas y unos 400.000 tokens leidos por problema en AutomationBench; unos 35.000 tokens generados por problema en SWE-bench Pro), de modo que una desviacion de milesimas por paso se amplifica. La calibracion y la validacion se disenaron para preservar la accion del modelo en puntos de decision criticos. El autor declara que las builds de 4 bits igualan a BF16 en tareas de extremo a extremo y que la fidelidad top-1 es del 97,5 % en FP8 y del 99,3 % en Q8_0. El despliegue en vLLM admite decodificacion especulativa MTP con `num_speculative_tokens: 3`.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de agente.
- Uso de herramientas y function calling; la model card documenta parsers `qwen3_xml` para tool calling en vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de proyector multimodal `mmproj` en llama.cpp.
- Ejecucion de tareas de automatizacion de navegador y de sistemas, evaluadas en AutomationBench.
- Resolucion de incidencias de repositorio y edicion de codigo, evaluadas en SWE-bench Pro.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos de la model card.
- Compatibilidad con modo de razonamiento mediante `--reasoning-parser qwen3` en vLLM.

## Casos de uso

- Agentes de automatizacion sobre sistemas internos: el modelo encadena decenas de llamadas a herramientas por tarea (unas 40 en AutomationBench) y esta calibrado para no degradar la accion en cada paso, lo que lo hace adecuado para flujos de RPA complejos.
- Resolucion automatica de incidencias en repositorios: con unos 35.000 tokens generados por problema en SWE-bench Pro, puede leer el codigo, localizar el fallo y proponer un parche dentro de un pipeline de CI/CD.
- Asistentes de codigo en local para desarrolladores con Mac: la build MLX-6bit cabe en 24 GB de memoria unificada a 32K de contexto, de modo que el codigo y los resultados de herramientas no salen del portatil.
- Atencion al cliente con acceso a datos privados: el modelo lee respuestas de API internas y bases de datos, y la cuantizacion permite desplegarlo en una maquina de 16-32 GB en lugar de exigir una GPU de 80 GB.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede recibir capturas, formularios escaneados o diagramas junto con instrucciones textuales y extraer la informacion estructurada.
- Despliegue en entornos con hardware restringido: la familia cubre Ascend 910B/910C, RTX 30/40/50 y CPU puro via llama.cpp, lo que permite servir el mismo modelo en el portatil del analista y en el centro de datos con resultados equivalentes.
- Servicio compatible con OpenAI en local: el script `select_quant.py` levanta un endpoint en el puerto 8000, util para integrar el agente en prototipos sin depender de proveedores externos.

## Benchmarks y rendimiento

La model card no publica puntuaciones absolutas de MMLU, HumanEval o GSM8K. Los datos disponibles son de fidelidad de la cuantizacion y de equivalencia entre builds:

| Metrica | Valor declarado |
|---|---|
| Fidelidad top-1 FP8 | 97,5 % |
| Fidelidad top-1 Q8_0 | 99,3 % |
| W4A16 frente a BF16 | aproximadamente equivalente en AutomationBench y SWE-bench Pro |
| Fidelidad top-1 EXL3-3.0bpw (RTX 4090) | 95,9 % |
| Fidelidad top-1 GGUF Q5_K_M | 98,4 % |
| Fidelidad top-1 GGUF Q4_K_M | 97,3 % |
| Fidelidad top-1 GGUF IQ4_XS | 97,0 % |
| Fidelidad top-1 GGUF Q3_K_M | 94,5 % |
| Fidelidad top-1 GGUF IQ3_XXS | 93,0 % |
| Fidelidad top-1 GGUF IQ2_M | 90,3 % |

No se han publicado resultados absolutos de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria para esta build MLX-6bit: 24 GB de memoria unificada para 32K de contexto y 30 GB para 128K, segun la model card; el repo pesa 22,8 GB.
- Hardware objetivo de esta build: Apple Silicon M1-M5; motores mlx-lm, mlx-vlm y LM Studio.
- Referencia del modelo base en BF16: requiere al menos una GPU de 80 GB.
- Referencia de la familia: la build de 8 bits cabe en una tarjeta de 48 GB con 32K de contexto; la build IQ2_M ocupa 10,8 GB y necesita unos 13,1 GB de memoria.
- Ejemplo con RTX 4090 (24 GB): EXL3-3.0bpw con 15,6 GB estimados o GGUF Q4_K_M con 19,1 GB estimados a 32.768 tokens.
- Opciones de despliegue: vLLM (FP8, INT8, NVFP4, W4A16, W4AFP8), vLLM-Ascend para 910B/910C, llama.cpp, Ollama, LM Studio, ExLlamaV3/TabbyAPI y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. La comparacion mas directa disponible es interna a la propia familia de cuantizaciones:

| Build | Peso | Memoria estimada (32K) | Fidelidad top-1 |
|---|---|---|---|
| MLX-6bit (esta) | 22,8 GB | 24 GB | no disponible |
| GGUF Q5_K_M | 19,8 GB | 21,5 GB | 98,4 % |
| GGUF Q4_K_M | 17,2 GB | 19,1 GB | 97,3 % |
| GGUF IQ2_M | 10,8 GB | 13,1 GB | 90,3 % |
| EXL3-3.0bpw | 13,5 GB | 15,6 GB | 95,9 % |

## Limitaciones y advertencias

- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Sesgos: no se publica informacion sobre sesgos conocidos ni sobre el proceso de alineamiento del modelo base.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; en tareas de agente, un paso incorrecto invalida el resto de la cadena, segun advierte el propio autor.
- Licencia: la OpenCSG Model and Dataset License no es una licencia de codigo abierto estandar; el uso comercial requiere solicitar autorizacion al correo indicado por el autor.
- Fidelidad de la cuantizacion: esta build de 6 bits no incluye cifra de fidelidad top-1 en la informacion disponible; las builds de 2-3 bits bajan hasta el 90,3 %, un nivel que el autor considera insuficiente para tareas de agente.
- Contexto: 32K es el valor recomendado para esta build en Apple Silicon; alcanzar 262.144 tokens exige configuraciones de memoria muy superiores.
- Madurez: el repositorio tiene 93 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Despliegue: la build esta atada a MLX y Apple Silicon; en otras plataformas hay que recurrir a otra de las 21 builds de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-MLX-6bit
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos de OpenCSG: https://huggingface.co/opencsg
- Licencia (OpenCSG Model and Dataset License): https://huggingface.co/opencsg/Agentic-27B-V2-MLX-6bit/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Coleccion en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion en OpenCSG: https://opencsg.com/collections/599
- Web de OpenCSG: https://opencsg.com/
- Organizacion en GitHub: https://github.com/OpenCSGs
- Contacto para licencia comercial: lorraineg@opencsg.com
