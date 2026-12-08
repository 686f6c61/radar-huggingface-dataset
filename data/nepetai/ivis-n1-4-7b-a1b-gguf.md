# nepetai/Ivis-N1.4-7B-A1B-GGUF

## Resumen

Ivis-N1.4-7B-A1B es un modelo de lenguaje de tipo agente desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudi) en colaboracion con Qissat Najah. Se presenta como parte de la familia Ivis-N1.4, una arquitectura hibrida que combina Mamba-2, Transformer con atencion GQA y un modulo MoE disperso. El modelo esta especializado en diseno web profesional (HTML5, Tailwind CSS, React, Node.js, SQL) y en la gestion de tiendas de comercio electronico mediante llamadas a herramientas estructuradas en JSON.

Con 6.939.037.248 parametros totales y aproximadamente 1.000 millones activos por token, el modelo prioriza el rendimiento en CPU y servidores modestos. Declara una ventana de contexto de 128K tokens y soporte para arabe, ingles, frances, espanol y aleman. La version publicada en Hugging Face es una cuantizacion GGUF Q5_K_M de 4,61 GB, lista para ejecutarse con Ollama o llama.cpp.

Su relevancia actual radica en el enfoque de eficiencia: un MoE con solo 1B de parametros activos que aspira a tareas de agente de produccion (generacion de codigo web, tool calling, gestion de catalogo) sobre hardware de consumo o CPU, bajo licencia Apache 2.0 y derivado de ibm-granite/granite-4.0-h-tiny.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + Transformer (GQA) + MoE disperso |
| Parametros totales | 6.939.037.248 (6,94B) |
| Parametros activos | Aproximadamente 1B (MoE disperso) |
| Longitud de contexto | 128K tokens (la model card indica 128K; el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q5_K_M (unica publicada en este repo) |
| Idiomas soportados | Arabe, ingles, frances, espanol, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas Transformer que emplean atencion con query grouping (GQA), mas un modulo de mezcla de expertos disperso que activa aproximadamente 1B de los 6,94B parametros totales por token. El modelo base declarado es ibm-granite/granite-4.0-h-tiny, lo que sugiere que la familia Ivis-N1.4 parte de la arquitectura hibrida Mamba-2/Transformer de Granite 4.0 y aplica un ajuste posterior orientado a agentes de diseno web y comercio electronico.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado especifico. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de la propia combinacion Mamba-2/GQA/MoE.

## Capacidades

- Generacion de texto conversacional en arabe, ingles, frances, espanol y aleman.
- Generacion de codigo para desarrollo web: HTML5, Tailwind CSS, React, Node.js y SQL.
- Llamadas a herramientas estructuradas en JSON, con etiquetas tool_call para integracion con agentes.
- Gestion de tiendas de comercio electronico: operaciones estructuradas sobre catalogo, pedidos u otros flujos de negocio.
- Razonamiento multi-paso orientado a agentes, segun la descripcion de la familia como "agent family".
- Ventana de contexto larga (128K tokens declarados) para conversaciones y documentos extensos.
- Inferencia eficiente en CPU y servidores modestos gracias a la activacion de solo ~1B parametros.

## Casos de uso

- Generacion de interfaces web: el modelo produce componentes HTML5 y Tailwind CSS, y puede integrarse en un pipeline que genere y valide vistas de forma automatizada en un editor o CMS.
- Prototipado rapido de aplicaciones React/Node.js: dado su enfoque en el stack web, sirve para generar scaffolding de componentes y endpoints en entornos de desarrollo internos.
- Agente de gestion de tienda online: mediante tool calling en JSON puede encadenar consultas y acciones sobre catalogo, stock o pedidos, con la ventaja de que el contexto de 128K permite arrastrar historial largo de la sesion.
- Atencion al cliente multilingue: al cubrir arabe, ingles, frances, espanol y aleman, puede gestionar conversaciones multi-turno en comercio electronico con contexto extenso.
- Asistente de consultas SQL: genera y explica consultas SQL para informes o paneles internos, integrable en herramientas de analitica.
- Despliegue en CPU o servidores de gama baja: al activar solo ~1B parametros y publicarse en GGUF Q5_K_M (4,61 GB), es adecuado para entornos sin GPU dedicada, por ejemplo un servicio interno en un servidor con CPU y RAM moderadas.
- Automatizacion de tareas de agente en local: ejecutable con Ollama en una sola orden (`ollama run hf.co/nepetai/Ivis-N1.4-7B-A1B-GGUF`) para prototipos y pruebas de flujos de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de tool calling, por lo que no es posible comparar su rendimiento con otros modelos de forma cuantitativa.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q5_K_M ocupa 4,61 GB; la inferencia completa requiere aproximadamente 5-6 GB de memoria (GPU o RAM unificada) para el modelo mas overhead de contexto.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100) puede alojar el modelo completo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; el modelo esta disenado ademas para ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/nepetai/Ivis-N1.4-7B-A1B-GGUF`) y llama.cpp (`llama-server`). No se mencionan vLLM ni TGI, y al ser un GGUF no es directamente compatible con esos servidores sin conversion.
- Latencia y throughput: no disponibles. La model card afirma "high throughput on simple CPUs" pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ivis-N1.4-7B-A1B | 6,94B | ~1B (MoE) | 128K | Apache 2.0 | GGUF |
| ibm-granite/granite-4.0-h-tiny (base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~7B densos (p. ej. familia Llama/Mistral/Qwen de 7-8B) | ~7-8B | densos | variable | variable | safetensors/GGUF |

No se dispone de datos de rendimiento del modelo ni de su base en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas no es posible. La principal diferencia declarada frente a modelos densos de tamano similar es la activacion de solo ~1B parametros por token y la especializacion en agentes de diseno web y comercio electronico.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes ni benchmarks; el rendimiento real en codigo, matematicas o tool calling es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la generacion de codigo y en llamadas a herramientas con esquemas JSON estrictos.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de alineacion, por lo que no se pueden evaluar sesgos de genero, culturales o linguisticos.
- Cobertura limitada a cinco idiomas declarados (ar, en, fr, es, de); el rendimiento fuera de ellos no esta garantizado.
- Aunque la model card declara 128K de contexto, el ejemplo de llama.cpp usa `-c 8192`; conviene verificar el comportamiento real en contextos largos antes de usarlo en produccion.
- Solo se publica la cuantizacion Q5_K_M en GGUF; no hay safetensors ni otras cuantizaciones en este repositorio, lo que limita el ajuste fino y el despliegue con servidores que requieran pesos completos.
- La model card tiene incoherencias menores (por ejemplo, el campo `base_model` apunta al propio repositorio GGUF en lugar del modelo original), lo que conviene tener en cuenta al evaluar su procedencia.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base (granite-4.0-h-tiny) por si anaden requisitos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-7B-A1B-GGUF
- Modelo base declarado: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843
