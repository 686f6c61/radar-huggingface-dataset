# rabindra-dahal/schema-vision-qwen2.5-3b-gguf

## Resumen

Schema-Vision-Qwen2.5-3B (GGUF) es un modelo de vision-lenguaje especializado en ingenieria de esquemas de bases de datos, derivado de Qwen/Qwen2.5-VL-3B-Instruct mediante un ajuste fino con QLoRA de 4 bits. Lo publica el usuario rabindra-dahal en Hugging Face bajo licencia Apache 2.0 y resuelve un problema muy concreto: la conversion bidireccional entre codigo ORM de SQLAlchemy 2.0 y diagramas entidad-relacion (ER) renderizados con Graphviz, en ambos sentidos (codigo a diagrama y diagrama a codigo).

El modelo tiene 3.085.938.688 parametros (aproximadamente 3,1 mil millones) y se distribuye en formato GGUF cuantizado a 4 bits (Q4_K_M) junto con un proyector multimodal mmproj en F16, lo que permite ejecutarlo en CPU o en GPU de consumo. Su relevancia actual radica en que ofrece una capacidad de vision-lenguaje local y ligera para tareas de documentacion y ingenieria inversa de bases de datos, sin depender de APIs externas.

La arquitectura subyacente es la de Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje no-thinking de salida directa, optimizado para inferencia rapida en CPU. El ajuste se realizo sobre 600 pares bidireccionales de SQLAlchemy 2.0 y Graphviz DOT con diagramas PNG renderizados en varias paletas de color y disenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL-3B-Instruct (transformer, no-thinking, salida directa) |
| Parametros totales | 3.085.938.688 (~3,1 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la configuracion de ejemplo usa num_ctx 4096 |
| Tipos de cuantizacion | Q4_K_M (4 bits) para los pesos; proyector multimodal mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (schema-vision-qwen2.5-3b-Q4_K_M.gguf y schema-vision-qwen2.5-3b-mmproj-f16.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje de arquitectura transformer con un proyector multimodal que conecta el codificador visual con el modelo de lenguaje. Se eligio la variante Instruct no-thinking, de salida directa, para favorecer una inferencia rapida en CPU. El ajuste fino se realizo con QLoRA de 4 bits (r=16, lora_alpha=16) mediante Unsloth, actualizando tanto las capas de vision como las de lenguaje.

El dataset de entrenamiento consta de 600 pares bidireccionales que cubren SQLAlchemy 2.0 (modelos `Mapped` con claves primarias, claves foraneas, restricciones de unicidad y relaciones) y Graphviz DOT con diagramas PNG renderizados en multiples paletas de color y disenos. La tarea es bidireccional: convertir codigo ORM en diagramas ER/UML y reconstruir codigo ORM valido a partir de imagenes de esquemas. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python ORM: produce modelos SQLAlchemy 2.0 con `Mapped`, `mapped_column`, claves primarias, claves foraneas, restricciones de unicidad y relaciones.
- Generacion de diagramas: convierte modelos SQLAlchemy en sintaxis Graphviz DOT para renderizar diagramas ER/UML en PNG.
- Comprension de imagenes: lee diagramas de esquema de bases de datos en PNG y reconstruye el codigo ORM correspondiente.
- Razonamiento visual sobre esquemas: identifica tablas, columnas, claves y relaciones en diagramas.
- Conversacion multi-turno: el pipeline es image-text-to-text con soporte conversacional.
- Capacidad multimodal imagen-texto: entrada de imagenes y texto, salida de texto.
- No dispone de modo thinking (la arquitectura base es no-thinking de salida directa).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Documentacion automatica de bases de datos: a partir de un modelo SQLAlchemy existente, el modelo genera el codigo Graphviz DOT y se renderiza un diagrama ER en PNG, lo que permite mantener la documentacion de esquemas actualizada en pipelines de integracion continua.
- Ingenieria inversa de esquemas: se sube una imagen PNG de un diagrama ER (por ejemplo, de una documentacion heredada) y el modelo reconstruye los modelos SQLAlchemy 2.0 con claves primarias, foraneas y relaciones, acelerando la migracion de sistemas legacy.
- Revision de diseno de bases de datos: el modelo puede convertir un esquema a diagrama para que el equipo detecte relaciones mal definidas o restricciones ausentes antes de aplicar migraciones.
- Generacion de codigo ORM en prototipado: durante el diseno inicial de una aplicacion, el modelo produce modelos SQLAlchemy a partir de un diagrama dibujado a mano o exportado de una herramienta, reduciendo el trabajo manual de transcripcion.
- Formacion y onboarding tecnico: los equipos pueden generar diagramas visuales de esquemas complejos para explicar la estructura de datos a nuevos desarrolladores, con la ventaja de ejecutarse en local sin enviar informacion sensible a servicios externos.
- Integracion en herramientas de desarrollo locales: mediante LM Studio u Ollama, el modelo se expone como servidor compatible con la API de OpenAI y se integra en scripts Python que generan y renderizan diagramas con la libreria Graphviz.
- Automatizacion de documentacion en CI/CD: un script puede detectar cambios en los modelos SQLAlchemy y regenerar los diagramas PNG como artefactos del pipeline, gracias a que el modelo cabe en CPU y no requiere GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados Q4_K_M ocupan aproximadamente 1,8 GB y el proyector multimodal mmproj F16 aproximadamente 1,3 GB, con un total de unos 3,3 GB en disco (tamano del repo). La memoria en ejecucion depende de la longitud de contexto y del backend; con num_ctx 4096 el consumo es moderado y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible. Por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 con holgura, y tambien en A100 o H100 si se dispone de ellas.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M y el proyector F16.
- Opciones de despliegue: LM Studio (GUI y servidor local en http://localhost:1234/v1), Ollama (mediante Modelfile con los dos GGUF), y cualquier runtime compatible con GGUF y mmproj. La model card no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La model card recomienda ajustar el pool de hilos de CPU al numero de nucleos fisicos y desactivar Flash Attention, Unified KV Cache y Offload KV Cache a GPU cuando se ejecuta en CPU, ya que Flash Attention en CPU corrompe las coordenadas de imagen de Qwen2.5-VL y produce salida ilegible.
- Ajustes recomendados: Max Response Length de 2048 a 4096 tokens, temperatura 0,1, y GPU Offload = 0 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schema-Vision-Qwen2.5-3B (GGUF) | ~3,1 mil millones | no disponible (ejemplo con 4096) | Especializado en SQLAlchemy 2.0 y diagramas ER con Graphviz | Apache 2.0 | Hugging Face, GGUF para LM Studio y Ollama |
| Qwen2.5-VL-3B-Instruct | ~3,1 mil millones | no disponible en la informacion proporcionada | Vision-lenguaje generalista | Apache 2.0 | Hugging Face |
| Otros modelos vision-lenguaje de ~3B | no disponible | no disponible | Vision-lenguaje generalista | no disponible | no disponible |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-VL-3B-Instruct es la referencia directa, del que este modelo se diferencia por el ajuste fino especifico en esquemas de bases de datos y por su distribucion en GGUF con proyector multimodal.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino se realizo sobre 600 pares de SQLAlchemy 2.0 y Graphviz DOT, por lo que su rendimiento fuera de ese dominio (otros ORM, otros lenguajes, otros formatos de diagrama) no esta garantizado.
- Riesgo de alucinacion: al ser un modelo de 3B ajustado con pocos datos, puede generar codigo ORM o DOT sintacticamente valido pero semanticamente incorrecto, o inventar tablas y relaciones no presentes en la imagen.
- Coordenadas de imagen: la model card advierte de que Flash Attention en CPU corrompe las coordenadas de imagen de Qwen2.5-VL y produce salida ilegible; es necesario desactivarlo en ese escenario.
- Truncamiento de salida: los diagramas Graphviz HTML de varias tablas pueden truncarse si la longitud maxima de respuesta es insuficiente; se recomienda 2048 a 4096 tokens.
- Idiomas: no se especifican los idiomas soportados; el material de entrenamiento y los ejemplos estan en ingles.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat de produccion: la model card menciona una nota sobre Ollama en la que, si la version local usa `PROJECTOR` en lugar de `ADAPTER` para GGUF de vision, hay que sustituir la directiva; conviene verificar la compatibilidad con la version de Ollama desplegada.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabindra-dahal/schema-vision-qwen2.5-3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
