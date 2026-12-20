# ynashat/Zill-Core-Gemma-E2B-GGUF

## Resumen

Zill Core Gemma E2B es un ajuste fino (fine-tune) en formato GGUF del modelo Gemma 4 E2B-it de Google, desarrollado por el usuario independiente ynashat. Su objetivo es ofrecer un asistente conversacional en arabe egipcio que piensa y responde directamente en ese dialecto, sin traduccion intermedia, y que puede ejecutarse en telefono movil sin conexion a internet. No se entrena desde cero: parte de los pesos de Gemma 4 E2B-it (licencia Apache-2.0) y anade un proceso de entrenamiento orientado al razonamiento en arabe egipcio.

El modelo se distribuye cuantizado en Q4_K_M con un tamano de repositorio de 3,4 GB y 4.647.450.147 parametros segun los metadatos del Hub. La model card lo marca explicitamente como version beta, sin puntuaciones de benchmark publicadas, y con verificacion manual unicamente. Su relevancia actual radica en ser un ejemplo de adaptacion dialectal de un modelo pequeno para despliegue local en dispositivos con recursos limitados, un nicho poco cubierto por los modelos generalistas.

La ficha se basa exclusivamente en la informacion disponible en el Hub y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B-it; detalles internos no disponibles) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (unica version publicada en el repo) |
| Idiomas soportados | Arabe (con enfasis en dialecto egipcio) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E2B-it de Google, un transformer de aproximadamente 4.650 millones de parametros. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) en la informacion proporcionada.

El ajuste fino se centra en el razonamiento en arabe egipcio. Segun la model card, los ejemplos de razonamiento provienen de un modelo profesor abierto de mayor tamano (Gemma 4, Apache-2.0) que pensaba antes de responder; ese razonamiento se tradujo una unica vez al arabe egipcio de forma offline durante la preparacion de los datos. En inferencia, el modelo piensa directamente en arabe sin traducir. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que la verificacion se hizo manualmente, sin benchmarks.

## Capacidades

- Generacion de texto conversacional en arabe egipcio e ingles.
- Razonamiento en arabe egipcio de forma explicita: segun la model card, genera entre 13 y 35 lineas de razonamiento en tres pruebas cortas, usando etiquetas think.
- Capacidad de admitir desconocimiento: respondio "no lo se" ante un cientifico y una novela inventados en las pruebas manuales.
- Tono calido con uso de emojis cuando resultan apropiados.
- Plantilla de chat de Gemma 4 (compatible con `--jinja` en llama-server).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (solo razonamiento de un paso verificado manualmente).
- Capacidades multilingues: limitadas a arabe (egipcio) e ingles.
- Vision y audio: no probadas segun la model card.
- Modo thinking: si, con etiquetas think.

## Casos de uso

- Asistente conversacional offline en movil: el modelo pesa 3,4 GB y funciona sin conexion en dispositivos con 6 GB de RAM o mas, lo que permite integrarlo en aplicaciones de chat local para usuarios araboparlantes sin depender de la nube.
- Atencion al cliente en arabe egipcio: su entrenamiento especifico en dialecto egipcio lo hace adecuado para conversaciones multi-turno con usuarios de Egipto, donde los modelos generalistas suelen responder en arabe estandar (MSA) y resultar menos naturales.
- Educacion y tutoria en arabe: el razonamiento explicito en arabe egipcio permite mostrar al estudiante el proceso de resolucion paso a paso en su propio dialecto.
- Prototipado de aplicaciones de razonamiento local: sirve como base para desarrolladores que quieran experimentar con modelos que piensan en arabe sin coste de API, ejecutandolo con llama.cpp o llama-server.
- Traduccion y normalizacion dialectal: puede emplearse para convertir texto en arabe estandar a arabe egipcio coloquial en tareas de preprocesamiento o generacion de contenido.
- Chatbot de bajo coste en entornos con hardware limitado: al ser un modelo de ~4,6B parametros cuantizado a Q4_K_M, cabe en GPUs de consumo y en CPUs modernas, adecuado para prototipos y demos.
- Generacion de respuestas con tono cercano: su tendencia a usar emojis y un registro calido encaja en aplicaciones de bienestar o asistencia personal en dialecto egipcio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la version solo se verifico a mano y que aun no hay puntuaciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para la cuantizacion Q4_K_M publicada (tamano del repositorio); se recomienda margen adicional para el contexto (el ejemplo usa 4096 tokens).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con 6 GB o mas de VRAM deberia poder cargarlo en Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM (por ejemplo, RTX 3060 6 GB o superiores); el autor indica que tambien funciona en moviles con 6 GB de RAM o mas.
- Opciones de despliegue: llama.cpp / llama-server (ejemplo de la model card: `llama-server -m Zill-Core-Gemma-E2B-v1-Q4_K_M.gguf --jinja -c 4096`); compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Zill Core Gemma E2B (GGUF) | ~4,65B | no disponible | ar (egipcio), en | Apache-2.0 | GGUF Q4_K_M | Fine-tune de Gemma 4 E2B-it, beta, sin benchmarks |
| Gemma 4 E2B-it (base) | ~4,65B | no disponible | multilingue | Apache-2.0 | safetensors (original) | Modelo base de Google; no especializado en dialecto egipcio |
| Alternativas de ~4-5B en arabe | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion solida disponible es con su modelo base, Gemma 4 E2B-it: Zill Core anade entrenamiento en arabe egipcio y razonamiento en ese dialecto, a costa de un alcance mas estrecho de idiomas y de ser una version beta sin evaluacion cuantitativa.

## Limitaciones y advertencias

- Version beta: el autor advierte de que puede inventar hechos y cometer errores de razonamiento; recomienda verificar nombres, fechas, libros y respuestas medicas, legales o financieras.
- Poemas e historias son debiles por falta de ejemplos de entrenamiento.
- Riesgo de alucinacion presente y reconocido explicitamente en la model card.
- Idiomas limitados a arabe (egipcio) e ingles; no se garantiza arabe estandar ni otros dialectos.
- Vision y audio no han sido probadas.
- Longitud de contexto no documentada; el ejemplo de despliegue usa 4096 tokens, por lo que contextos mayores no estan validados.
- Licencia Apache-2.0: permite uso comercial, pero el autor senala que las aplicaciones publicas deben anadir sus propias salvaguardas y que el usuario es responsable del uso.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Requiere al menos 6 GB de RAM en movil segun el autor.

## Enlaces

- Hugging Face: https://huggingface.co/ynashat/Zill-Core-Gemma-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it (referenciado en los metadatos del Hub)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
