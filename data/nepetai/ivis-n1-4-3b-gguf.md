# nepetai/Ivis-N1.4-3B-GGUF

## Resumen

Ivis-N1.4-3B es un modelo de lenguaje conversacional de 3.191.396.096 parámetros (aproximadamente 3,2 mil millones) desarrollado por Nepetai AI Research, liderado por Al-Hasan Al-Mazhani en Yeda (Arabia Saudí), en colaboración con la empresa Qissat Najah. Se distribuye como un derivado afinado del modelo ibm-granite/granite-4.0-h-micro y está especializado en dos tareas concretas: diseño web profesional (HTML5, Tailwind CSS, React, Node.js y SQL) y gestión de tiendas de comercio electrónico mediante llamadas a herramientas estructuradas en JSON.

La model card declara una arquitectura híbrida que combina Mamba-2 con capas Transformer con atención GQA y un mecanismo de mezcla de expertos disperso (Sparse MoE), además de una ventana de contexto de 128K tokens. Esta ficha se centra en la versión publicada en Hugging Face, que es una cuantización GGUF Q5_K_M de 2,12 GB, pensada para ejecutarse en CPU y en GPU de consumo mediante Ollama o llama.cpp.

Su relevancia actual reside en la combinación de un tamaño reducido, una licencia permisiva Apache 2.0 y una orientación explícita a agentes de comercio electrónico y generación de código web, lo que permite desplegarlo en entornos con recursos limitados. No obstante, la información pública disponible es escasa y procede casi exclusivamente de la model card del autor, por lo que varias especificaciones no pueden verificarse de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer (GQA) + Sparse MoE, según la model card |
| Parámetros totales | 3.191.396.096 (3,2B; la model card indica 3,25B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K tokens (declarado en la model card) |
| Tipos de cuantización | GGUF Q5_K_M (versión publicada); otras no disponibles |
| Idiomas soportados | Árabe (ar), inglés (en), francés (fr), español (es), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como origen del dato de parámetros) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida que combina capas Mamba-2 (modelo de espacio de estados) con capas Transformer que emplean atención con consultas agrupadas (GQA), junto con un mecanismo de mezcla de expertos disperso (Sparse MoE). El modelo base es ibm-granite/granite-4.0-h-micro, sobre el que se ha realizado un ajuste fino orientado a agentes de diseño web y comercio electrónico. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares.

Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de la mención a Mamba-2. La información sobre el proceso de entrenamiento y el ajuste fino es, por tanto, muy limitada y procede únicamente de la model card del autor.

## Capacidades

- Generación de texto conversacional en árabe, inglés, francés, español y alemán.
- Generación de código para diseño web: HTML5, Tailwind CSS, React, Node.js y SQL.
- Gestión de tiendas de comercio electrónico mediante llamadas a herramientas estructuradas en JSON (tool calling).
- Soporte de agentes y razonamiento multi-paso orientado a tareas de comercio electrónico y desarrollo web, según la model card.
- Capacidad multilingüe limitada a los cinco idiomas declarados.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Generación de componentes de interfaz web: el modelo puede producir código HTML5 con clases de Tailwind CSS y componentes React a partir de descripciones en lenguaje natural, aprovechando su especialización declarada en diseño web.
- Automatización de tareas de backend: puede generar consultas SQL y fragmentos de código Node.js para operaciones CRUD en una tienda en línea.
- Agente de gestión de comercio electrónico: mediante tool calling con JSON estructurado, puede invocar funciones para consultar inventario, crear pedidos o actualizar precios.
- Asistente de atención al cliente en tiendas: con una ventana de contexto de 128K tokens, puede mantener conversaciones multi-turno con historial extenso de pedidos y catálogo.
- Prototipado rápido en CPU: al distribuirse como GGUF Q5_K_M de 2,12 GB, permite ejecutar un agente de desarrollo web en portátiles sin GPU dedicada mediante Ollama o llama.cpp.
- Soporte multilingüe para mercados europeos y de Oriente Medio: puede atender consultas en árabe, francés, español, alemán e inglés en un mismo flujo de comercio electrónico.
- Integración en pipelines de CI/CD para generación de snippets de código y documentación técnica en proyectos web de pequeño tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB con la cuantización Q5_K_M publicada (2,12 GB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); en GPU de gama alta como A100 u H100 el modelo queda infrautilizado, aunque puede ejecutarse.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/nepetai/Ivis-N1.4-3B-GGUF`), llama.cpp (`llama-server`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; la model card menciona "alto rendimiento en CPU simples" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ivis-N1.4-3B | 3,2B | 128K (declarado) | Apache 2.0 | GGUF | Especializado en web y comercio electrónico |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva Ivis |
| Qwen2.5-Coder-3B | 3,1B | 32K (típico) | Apache 2.0 | safetensors, GGUF | Orientado a código, sin especialización en comercio electrónico |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Uso general, licencia con restricciones |

La comparación con alternativas se basa en categorías de tamaño y tarea; no se dispone de resultados de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- La información pública procede casi exclusivamente de la model card del autor; no hay verificación independiente de la arquitectura híbrida Mamba-2 + MoE declarada.
- Riesgo de alucinación en la generación de código y en llamadas a herramientas JSON, especialmente en tareas fuera de su dominio de especialización.
- Contexto declarado de 128K tokens, pero sin datos sobre degradación del rendimiento en ventanas largas.
- Idiomas limitados a cinco; no se documenta cobertura de otros idiomas.
- Licencia Apache 2.0, lo que permite uso comercial, pero el modelo base (granite-4.0-h-micro) también es Apache 2.0, por lo que no se identifican restricciones adicionales conocidas.
- El modelo tiene pocas descargas (313) y ningún like en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-3B-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn del autor: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843
