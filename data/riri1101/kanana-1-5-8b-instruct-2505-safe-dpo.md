# riri1101/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

`riri1101/kanana-1.5-8b-instruct-2505-Safe-DPO` es un modelo de generacion de texto de tipo Llama con 8.030.285.824 parametros (aproximadamente 8.000 millones), publicado en Hugging Face por el usuario `riri1101` bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) derivado de un modelo previo del mismo autor con el mismo identificador, entrenado supuestamente con las librerias Unsloth y TRL de Hugging Face, segun indica la model card.

La ficha disponible es extremadamente escasa: la model card se limita a una plantilla autogenerada de "Uploaded finetuned model" con los campos de autor, licencia y modelo base, sin informacion sobre datos de entrenamiento, contexto, cuantizaciones ni resultados de evaluacion. El repositorio ocupa 16,1 GB en formato safetensors y declara el idioma ingles (`en`) como unico soportado.

Su relevancia es limitada: el modelo no registra descargas ni "likes" en el momento de la consulta y no aporta documentacion tecnica verificable. Se incluye esta ficha para dejar constancia de sus datos disponibles y de las carencias documentales, de cara a evaluaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun el tag `llama`) |
| Parametros totales | 8.030.285.824 (~8,03 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La unica informacion tecnica disponible indica que el modelo sigue la arquitectura Llama (tag `llama`) con 8.030.285.824 parametros. La model card menciona que fue entrenado "2x faster" con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un ajuste fino supervisado (SFT) o un proceso de preferencias tipo DPO, aunque no se especifica el metodo exacto ni el dataset utilizado. El nombre del repositorio incluye la cadena "Safe-DPO", lo que apunta a un ajuste por preferencias orientado a seguridad, pero no hay documentacion que lo confirme.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o tecnicas de alineacion adicionales, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica la longitud de contexto nativa ni si se aplico alguna extension de contexto.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational` en los metadatos del Hub).
- Razonamiento y generacion de codigo: no hay documentacion que confirme capacidades especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo "thinking", vision, audio): no disponibles.
- El tag `unsloth` indica compatibilidad con el flujo de entrenamiento de Unsloth, no una capacidad del modelo en inferencia.

## Casos de uso

- Generacion de texto en ingles para prototipos: el modelo puede emplearse como base para experimentos de generacion conversacional en ingles mediante `transformers` o `text-generation-inference`, dado que expone la interfaz estandar de Llama.
- Ajuste fino adicional con Unsloth: al haberse entrenado con Unsloth y TRL, es un candidato para continuar el ajuste fino en GPU de consumo con tecnicas LoRA/QLoRA, aunque no se documentan recetas.
- Evaluacion comparativa de modelos de 8B: sirve como punto de referencia en estudios internos sobre ajustes por preferencias ("Safe-DPO"), siempre que se valide su comportamiento frente a modelos con documentacion completa.
- Integracion en pipelines de Hugging Face: al ser compatible con `transformers` y `text-generation-inference`, puede desplegarse en infraestructura estandar de inferencia sin adaptadores personalizados.
- Experimentos de alineacion y seguridad: el nombre sugiere un ajuste orientado a seguridad, por lo que puede usarse como caso de estudio en investigacion sobre DPO, aunque sin garantias documentadas.
- No se recomienda su uso en produccion con clientes reales: la ausencia de benchmarks, de documentacion de contexto y de evaluaciones de sesgo impide validar su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~8B en safetensors, la carga en precision completa (fp32) requeriria del orden de 32 GB, en bf16/fp16 unos 16 GB, y en cuantizacion de 4 bits aproximadamente 5-6 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, un modelo de 8B en bf16 cabe en A100 40GB, H100 80GB, L40S o RTX 4090 24GB; en cuantizacion 4-bit podria caber en GPUs de 8-12 GB.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en bf16 y en GPUs de 8-12 GB con cuantizacion, pero no hay confirmacion del autor.
- Opciones de despliegue: `transformers`, `text-generation-inference` (segun los tags), y potencialmente `llama.cpp`/Ollama si se generan pesos GGUF, aunque el repo no incluye esas variantes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| `riri1101/kanana-1.5-8b-instruct-2505-Safe-DPO` | ~8,03 B | no disponible | Apache 2.0 | Minima (plantilla autogenerada) |
| Llama 3.1 8B Instruct | ~8 B | 128K tokens | Llama 3.1 Community License | Completa, con benchmarks |
| Mistral 7B Instruct | ~7,3 B | 32K tokens | Apache 2.0 | Completa, con benchmarks |
| Qwen2.5 7B Instruct | ~7,6 B | 128K tokens | Apache 2.0 (con condiciones) | Completa, con benchmarks |

La comparativa se ofrece solo como referencia de categoria (modelos densos de ~7-8B en ingles); no hay datos de rendimiento del modelo de `riri1101` que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es una plantilla sin datos de entrenamiento, contexto ni evaluaciones.
- Riesgo de alucinacion: no evaluado; sin benchmarks no puede acotarse.
- Sesgos conocidos: no documentados.
- Limitacion de idioma: solo se declara ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base declarado es el propio repositorio (`riri1101/kanana-1.5-8b-instruct-2505-Safe-DPO`), lo que genera una referencia circular y no permite rastrear la procedencia real de los pesos ni sus obligaciones heredadas.
- Caveat de produccion: el nombre "Safe-DPO" sugiere un ajuste de seguridad, pero no hay evidencia publicada de evaluaciones de seguridad; no debe asumirse un comportamiento alineado.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en diciembre de 2026 segun los metadatos: no hay comunidad que haya validado su calidad.
- El tamano del repo (16,1 GB) es coherente con pesos en bf16 de un modelo de 8B, pero no se incluyen cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/riri1101/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (mencionado en la model card): https://github.com/unslothai/unsloth
- TRL de Hugging Face (mencionado en la model card): https://github.com/huggingface/trl
