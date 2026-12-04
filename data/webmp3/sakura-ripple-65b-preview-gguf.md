# webmp3/Sakura-Ripple-65B-Preview-GGUF

## Resumen

Sakura-Ripple-65B-Preview-GGUF es una cuantización comunitaria en formato GGUF del modelo Ripple-65B-Preview, desarrollado originalmente por ricursiveAI. Publicada por el usuario webmp3 bajo licencia Apache 2.0, la ficha corresponde a una derivación no oficial que empaqueta los pesos del modelo base en cuatro niveles de cuantización (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) para su uso en llama.cpp y herramientas compatibles. El modelo base emplea una arquitectura propietaria denominada `ricursive` y cuenta con 64.782.689.360 parámetros totales (unos 64,8 mil millones).

La relevancia de esta publicación radica en que permite ejecutar un modelo de escala 65B en hardware más modesto: el archivo Q4_K_M ocupa 38,8 GB frente a los 129,6 GB del GGUF BF16 original, lo que reduce los requisitos de memoria en un 70 %. Está pensado para desarrolladores que necesitan desplegar inferencia local o en servidores con recursos limitados sin renunciar a un modelo de gran tamaño, y ofrece compatibilidad con llama.cpp, LM Studio y Ollama mediante el servidor compatible con la API de OpenAI.

La información disponible sobre el modelo base es escasa: la model card de esta cuantización no detalla el contexto máximo, la composición del dataset de entrenamiento ni resultados de benchmarks. Se trata, por tanto, de una ficha técnica de la cuantización, no de una evaluación de capacidades del modelo subyacente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ricursive` (familia transformer, según nomenclatura del autor; detalles internos no disponibles) |
| Parametros totales | 64.782.689.360 (≈64,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero no se confirma como máximo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Tamano del repo | 139,3 GB |
| Modelo base | ricursiveAI/Ripple-65B-Preview (commit `da94cc013a8fda04a502f0a185083c7099ea06c1`) |
| Fuente de cuantizacion | AtomicChat/Ripple-65B-Preview-GGUF, archivo `Ripple-65B-Preview-BF16.gguf` (commit `df550a7178a87bbfb6ee2bdbd37603c553d536ee`) |
| Fecha de creacion | 2026-11-07 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo base declara una arquitectura denominada `ricursive`, sin que la model card proporcione detalles sobre su funcionamiento interno (número de capas, mecanismo de atención, uso de mezcla de expertos o técnicas híbridas). Los parámetros totales ascienden a 64,8 mil millones, lo que sitúa al modelo en la categoría de 65B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

En cuanto al proceso de cuantización, esta publicación realiza una **recuantización a partir de un GGUF BF16 existente**, no una conversión directa desde safetensors. No se ejecutó calibración con matriz de importancia. Las etiquetas de cuantización corresponden a los presets de llama.cpp; como es habitual, algunos tensores (por ejemplo, pesos de normalización) se mantienen en mayor precisión, por lo que no todos los tensores están en el tipo nominal. Los archivos fueron validados estructuralmente y probados con inferencia real en llama.cpp build `b12189-80d2c0c2c`, generando texto correctamente en cada caso.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica uso previsto para diálogo multi-turno.
- Soporte multilingüe limitado a inglés y chino, según los metadatos de idioma.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con APIs compatibles con OpenAI a través de llama-server.
- Ejecución local mediante llama.cpp, LM Studio y Ollama (estas dos últimas no verificadas por el autor de la cuantización).
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o modo de pensamiento en la información disponible.
- No se mencionan etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Despliegue local de un modelo de 65B en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU: la cuantización Q4_K_M (38,8 GB) permite cargar el modelo en una sola GPU profesional o repartirlo entre dos consumer de gama alta, algo inviable con el BF16 original de 129,6 GB.
- Servicio de chat compatible con OpenAI: mediante `llama-server -hf webmp3/Sakura-Ripple-65B-Preview-GGUF:Q4_K_M -c 8192 --port 8080` se expone una API en `/v1` que puede conectarse a clientes existentes sin cambios de código, útil para prototipado interno.
- Experimentación en investigación: investigadores que quieran evaluar el comportamiento del modelo Ripple-65B sin disponer de infraestructura para el checkpoint completo pueden usar la versión Q2_K (23,7 GB) en una sola GPU de 24 GB, aceptando la pérdida de calidad asociada.
- Atención al cliente en inglés o chino: el tag conversacional y los idiomas soportados permiten construir asistentes multi-turno para mercados anglófonos y sinófonos, con la ventaja de ejecución on-premise para datos sensibles.
- Inferencia en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos no salen del perímetro de la organización, adecuado para sectores regulados.
- Pruebas de integración en pipelines de CI: la disponibilidad de cuatro niveles de cuantización permite seleccionar el equilibrio tamaño/calidad según el hardware del runner, desde Q2_K para pruebas rápidas hasta Q5_K_M para validaciones de mayor fidelidad.
- Educación y demostraciones: LM Studio permite buscar el modelo por nombre y cargarlo con interfaz gráfica, lo que facilita talleres y demostraciones sin configuración de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark de código, perplejidad o calidad salvo que se liste un valor medido, y no se incluye ninguno. Tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (además de memoria para contexto y overhead):
  - Q2_K: ~23,7 GB de pesos; viable en GPU de 24 GB con contexto reducido.
  - Q3_K_M: ~31,0 GB; requiere GPU de 32 GB o reparto entre dos GPU.
  - Q4_K_M: ~38,8 GB; requiere GPU de 40-48 GB (A100 40GB, A6000 48GB) o dos consumer de 24 GB.
  - Q5_K_M: ~45,8 GB; requiere GPU de 48 GB o configuración multi-GPU.
- GPU recomendadas: A100 40GB/80GB, H100, A6000 48GB para los niveles superiores; RTX 4090 (24 GB) solo para Q2_K o con offload parcial a CPU.
- Configuraciones consumer: dos RTX 4090 o RTX 3090 permiten Q4_K_M con reparto de capas; una sola 4090 solo admite Q2_K con contexto limitado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio y Ollama. Se requiere una build de llama.cpp que soporte la arquitectura `ricursive`; la build probada es `b12189-80d2c0c2c`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-Ripple-65B-Preview (esta ficha) | 64,8 B | no disponible | GGUF (Q2_K–Q5_K_M) | Apache 2.0 | Cuantización comunitaria; arquitectura `ricursive` |
| Ripple-65B-Preview (base) | 64,8 B | no disponible | safetensors / GGUF BF16 | Apache 2.0 | Modelo original de ricursiveAI; 129,6 GB en BF16 |
| Alternativas de ~65B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada para comparar con Llama, Qwen u otros modelos de escala similar |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de la misma categoría. Cualquier comparación de rendimiento requeriría benchmarks que no se han publicado.

## Limitaciones y advertencias

- Cuantización no oficial: es una publicación comunitaria independiente, no respaldada por ricursiveAI; los errores de cuantización no serán corregidos por el autor original.
- Recuantización desde GGUF BF16 sin calibración con matriz de importancia: la calidad puede degradarse más que en cuantizaciones calibradas, especialmente en Q2_K y Q3_K_M.
- No hay benchmarks ni métricas de perplejidad publicadas: no es posible cuantificar la pérdida de calidad respecto al BF16.
- Idiomas limitados a inglés y chino: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto máximo no documentado: el ejemplo usa 8192 tokens, pero no se confirma si es el límite; planificar despliegues con contexto conservador.
- Compatibilidad dependiente de la build de llama.cpp: la arquitectura `ricursive` requiere versiones recientes; LM Studio y Ollama no fueron probados por el autor.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos de evaluación de fidelidad.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; conservar el aviso de atribución a ricursiveAI y a webmp3.
- Tamaño del repo (139,3 GB): la descarga completa es costosa; conviene descargar solo el archivo de cuantización deseado.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/webmp3/Sakura-Ripple-65B-Preview-GGUF
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Model card del modelo base en el commit de referencia: https://huggingface.co/ricursiveAI/Ripple-65B-Preview/blob/da94cc013a8fda04a502f0a185083c7099ea06c1/README.md
- GGUF de origen de la recuantización: https://huggingface.co/AtomicChat/Ripple-65B-Preview-GGUF
- llama.cpp (build probada `b12189-80d2c0c2c`): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
