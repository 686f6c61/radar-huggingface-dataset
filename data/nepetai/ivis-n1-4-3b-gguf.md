# nepetai/Ivis-N1.4-3B-GGUF

## Resumen

Ivis-N1.4-3B es un modelo de lenguaje de 3.191.396.096 parámetros (aproximadamente 3,25B según la model card) desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudí) en colaboración con Qissat Najah. Se distribuye como cuantización GGUF Q5_K_M de 2,12 GB y está construido sobre el modelo base ibm-granite/granite-4.0-h-micro de IBM, del que hereda la licencia Apache 2.0. La familia Ivis-N1.4 se presenta como una arquitectura híbrida que combina Mamba-2, Transformer con atención GQA y un MoE disperso, orientada a tareas de agente.

El modelo está especializado en dos dominios concretos: diseño web profesional (HTML5, Tailwind CSS, React, Node.js, SQL) y gestión de tiendas de comercio electrónico mediante llamadas a herramientas estructuradas en JSON. Declara una ventana de contexto de 128K tokens y un enfoque de alto rendimiento sobre CPU, lo que lo sitúa como una opción de despliegue ligero para agentes de producción en entornos con recursos limitados.

Su relevancia actual radica en la combinación de tamaño reducido, contexto largo y soporte multilingüe (árabe, inglés, francés, español y alemán) bajo licencia permisiva, lo que facilita su integración en pipelines de agentes y su ejecución en hardware de consumo mediante Ollama o llama.cpp. No obstante, el repositorio no incluye información detallada sobre el proceso de entrenamiento ni resultados de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer (GQA) + MoE disperso, según la model card |
| Parámetros totales | 3.191.396.096 (3,25B según la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K tokens (declarado) |
| Tipos de cuantización | GGUF Q5_K_M (única variante publicada en el repo) |
| Idiomas soportados | Árabe, inglés, francés, español, alemán |
| Licencia | Apache 2.0 (derivada de ibm-granite/granite-4.0-h-micro) |
| Formato de pesos | GGUF (safetensors como modelo base) |

## Arquitectura y entrenamiento

La model card describe Ivis-N1.4-3B como un modelo híbrido que combina capas Mamba-2 con capas Transformer que emplean atención con query grouping (GQA) y un componente de mezcla de expertos disperso (MoE). Esta combinación busca reducir el coste computacional en secuencias largas frente a un Transformer denso convencional, manteniendo la capacidad de razonamiento asociada a la atención. El modelo deriva del base ibm-granite/granite-4.0-h-micro, aunque no se especifica en la información disponible qué porcentaje de los pesos fue reentrenado ni qué técnica de ajuste se aplicó (fine-tuning supervisado, DPO u otra).

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de la mención a Mamba-2. Tampoco se detalla la configuración del MoE (número de expertos, top-k de enrutamiento) ni la distribución de capas híbridas.

## Capacidades

- Generación de texto conversacional multi-turno en cinco idiomas (árabe, inglés, francés, español y alemán).
- Generación de código para desarrollo web: HTML5, Tailwind CSS, React, Node.js y consultas SQL.
- Llamadas a herramientas estructuradas en JSON (tool calling) orientadas a operaciones de comercio electrónico.
- Comportamiento de agente para flujos multi-paso, según la etiqueta "agent" de la model card.
- Gestión de contexto largo gracias a la ventana declarada de 128K tokens.
- Ejecución eficiente en CPU mediante cuantización GGUF Q5_K_M.
- Soporte de despliegue compatible con endpoints (etiqueta "endpoints_compatible") y con Ollama.

## Casos de uso

- Generación de plantillas de comercio electrónico: el modelo puede producir componentes React con Tailwind CSS y esquemas SQL para catálogos de productos, aprovechando su especialización declarada en estas tecnologías.
- Agente de gestión de tienda online: mediante tool calling en JSON, puede encadenar operaciones como consultar stock, crear pedidos o actualizar precios en un backend, con la ventaja de su contexto de 128K para mantener el estado de la conversación.
- Asistente de diseño web en IDE: integrado en un plugin o CLI, genera y explica código HTML5/React y sugiere estilos Tailwind, con la ventaja de ejecutarse localmente en CPU.
- Atención al cliente multilingüe: al soportar árabe, inglés, francés, español y alemán, puede gestionar conversaciones de soporte en tiendas con clientela internacional en un único modelo.
- Prototipado rápido en entornos sin GPU: su tamaño de 2,12 GB en Q5_K_M permite desplegarlo con Ollama (`ollama run hf.co/nepetai/Ivis-N1.4-3B-GGUF`) en portátiles o servidores modestos.
- Automatización de documentación técnica: puede generar documentación de APIs y esquemas de bases de datos a partir de código existente, aprovechando el contexto largo para procesar repositorios completos.
- Backend de agentes en pipelines CI/CD: con llama-server y la API compatible con endpoints, puede integrarse como servicio de generación de código o validación de esquemas JSON en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el archivo Q5_K_M de 2,12 GB más overhead de contexto; el consumo crece con la longitud de contexto configurada (la KV cache para 128K tokens requiere memoria adicional significativa).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); en A100/H100 el modelo queda infrautilizado pero permite mayor paralelismo y contextos largos.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse íntegramente en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/nepetai/Ivis-N1.4-3B-GGUF`), llama.cpp (`llama-server -m Ivis-N1.4-3B-Q5_K_M.gguf --port 8080 -c 8192`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible; la model card afirma "alto rendimiento en CPU simples" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ivis-N1.4-3B | 3,25B | 128K | Apache 2.0 | GGUF Q5_K_M | Híbrido Mamba-2 + Transformer + MoE, especializado en web y e-commerce |
| ibm-granite/granite-4.0-h-micro | no disponible en la información | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva Ivis; sin especialización declarada |
| Alternativas de ~3B (p. ej. Qwen2.5-3B, Llama-3.2-3B) | ~3B | 32K-128K según variante | Licencias variables | GGUF, safetensors | No se dispone de datos comparativos de rendimiento en la información proporcionada |

No se dispone de resultados de benchmarks que permitan una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes de sesgos, alucinación o robustez; el modelo es de publicación reciente (diciembre de 2026) y sin descargas ni valoraciones en Hugging Face.
- La especialización declarada en web design y e-commerce puede implicar un rendimiento inferior en dominios generales frente al modelo base, aunque no hay datos que lo confirmen.
- El contexto de 128K es una cifra declarada; no se especifica si se validó con pruebas de aguja en pajar ni cómo degrada la calidad en longitudes extremas.
- La model card no detalla el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar riesgos de contaminación o de sesgos lingüísticos y culturales.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base ibm-granite/granite-4.0-h-micro antes de desplegarlo en producción.
- Solo se distribuye la cuantización Q5_K_M; no hay variantes Q4, Q8 ni pesos safetensors del modelo ajustado, lo que limita el ajuste fino posterior.
- El pipeline no está declarado en Hugging Face, lo que puede afectar a la integración automática con algunas herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-3B-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843
