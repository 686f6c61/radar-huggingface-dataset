# nvidia/BioReason-Pro-2-9B-SFT

## Resumen

BioReason-Pro 2 SFT es un modelo multimodal proteina-lenguaje desarrollado por NVIDIA dentro de su familia BioNeMo, orientado a la prediccion de funcion proteica a partir de la secuencia y del contexto biologico. Dado un input que combina la secuencia de aminoacidos, contexto textual (organismo, predicciones previas de GO-GPT, resultados de InterProScan y parejas de interaccion conocidas) y, opcionalmente, la estructura tridimensional en formato PDB o mmCIF, el modelo genera una traza de razonamiento, un resumen funcional y terminos Gene Ontology (GO). Es un checkpoint de ajuste supervisado (SFT) entrenado sobre 272.688 trazas de razonamiento del corpus Wang Lab, y cuenta con una variante posterior entrenada con RL mediante GRPO.

Tecnicamente se apoya en un backbone Qwen3.5-9B (transformer decoder) afinado con LoRA y fusionado, un codificador de proteinas ESM3 open small congelado (1.400 millones de parametros, descargado aparte y no incluido en el checkpoint), un proyector de proteinas entrenado por NVIDIA y un codificador de grafo GO con su proyector. El checkpoint liberado contiene unos 8.950 millones de parametros, con una ventana de contexto textual de 16.384 tokens y un limite de 2.000 residuos por proteina.

Su relevancia actual radica en que combina razonamiento explicito con anotacion funcional estructurada (terminos GO), lo que facilita la revision experta y la generacion de hipotesis experimentales. Es un lanzamiento de investigacion inicial: los autores lo presentan explicitamente como generador de hipotesis sujetas a validacion, no como anotador verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal proteina-lenguaje (decoder Qwen3.5-9B + encoder ESM3 open small congelado + proyector de proteinas + encoder de grafo GO y proyector) |
| Parametros totales | 8.953.803.264 en el checkpoint liberado (unos 9,1 x 10^9); el encoder ESM3 open small (1,4 x 10^9) se descarga por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens de texto; hasta 2.000 residuos por proteina (las secuencias mas largas se truncan) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1); backbone Qwen3.5-9B bajo Apache 2.0; ESM3 open small bajo MIT; codigo bajo MIT; datos bajo CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con cuatro componentes: un decoder Qwen3.5-9B afinado mediante LoRA y fusionado en los pesos finales; un encoder de proteinas ESM3 open small congelado que no forma parte del checkpoint y se descarga por separado; un proyector de proteinas entrenado por NVIDIA que alinea las representaciones del encoder con el espacio del decoder; y un codificador de grafo GO con su proyector, tambien entrenado por NVIDIA, que incorpora la estructura de la ontologia. La entrada admite texto (organismo, predicciones de GO-GPT, opcionalmente InterProScan y parejas de interaccion), secuencia proteica en codigos de una letra y estructura en PDB o mmCIF.

Este checkpoint corresponde al ajuste supervisado sobre 272.688 trazas de razonamiento del corpus wanglab/bioreason-pro-v2. La variante RL parte de este mismo checkpoint y anade aprendizaje por refuerzo con Group Relative Policy Optimization (GRPO), implementado con el entrenador SkyRL. La salida es textual e incluye la traza de razonamiento, el resumen funcional y los terminos GO. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su origen en el corpus Wang Lab.

## Capacidades

- Prediccion de funcion proteica a partir de secuencia, generando terminos Gene Ontology (GO) anotados.
- Generacion de trazas de razonamiento explicitas que justifican la anotacion funcional.
- Produccion de un resumen funcional en lenguaje natural junto a los terminos GO.
- Procesamiento de contexto biologico textual: organismo, predicciones de GO-GPT, resultados de InterProScan y parejas de interaccion conocidas.
- Entrada estructural opcional en formato PDB o mmCIF (coordenadas atomicas 3D).
- Manejo de proteinas de hasta 2.000 residuos (truncando las mas largas).
- Capacidad de triaje sobre conjuntos amplios de proteinas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso agentico multi-paso, vision generica, audio ni modo thinking separado.

## Casos de uso

- Anotacion de proteinas poco caracterizadas: el modelo recibe la secuencia y el contexto del organismo y devuelve terminos GO con una traza de razonamiento que el biologo puede auditar antes de aceptar la anotacion.
- Generacion de hipotesis para guiar experimentos: a partir de la funcion inferida y su justificacion, el equipo disena ensayos de validacion dirigidos a las rutas o actividades enzimaticas sugeridas.
- Triaje de grandes conjuntos proteicos: procesar lotes de secuencias para priorizar cuales merecen caracterizacion experimental, usando la salida GO como criterio de seleccion.
- Enriquecimiento de pipelines de anotacion existentes: combinar las predicciones de GO-GPT con las del modelo y, opcionalmente, con InterProScan e interacciones conocidas para obtener una segunda opinion razonada.
- Analisis estructural asistido: cuando se dispone de estructura en PDB o mmCIF, incorporarla como entrada para refinar la prediccion funcional de proteinas con plegamiento informativo.
- Investigacion metodologica en prediccion de funcion proteica: usar el checkpoint SFT como linea base frente a la variante RL para estudiar el efecto del ajuste supervisado y del RL con GRPO.
- Revision experta asistida: emplear la traza de razonamiento como borrador de justificacion que el curador revisa y corrige, reduciendo el tiempo de documentacion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8.950 millones de parametros, en precision completa (bf16) el checkpoint ronda los 18 GB, por lo que se necesita al menos una GPU con 24 GB o mas; el encoder ESM3 open small anadido (1,4 x 10^9 parametros) incrementa el requisito.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan GPU de datacenter tipo A100 o H100 y, en el limite, GPUs de consumo con 24 GB o mas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del repo (18,5 GB) sugiere que una GPU de 24 GB podria ser el minimo practico en bf16.
- Opciones de despliegue: el autor remite al repositorio de GitHub NVIDIA-BioNeMo/BioReason-Pro-2 para instrucciones de inferencia, evaluacion y entrenamiento; la libreria declarada es bionemo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioReason-Pro 2 SFT (este) | 8,95 x 10^9 (mas 1,4 x 10^9 de ESM3 aparte) | 16.384 tokens; 2.000 residuos | Prediccion de funcion proteica con traza de razonamiento y terminos GO | OpenMDW 1.1 | Hugging Face y GitHub |
| BioReason-Pro 2 RL | 8,95 x 10^9 (mas ESM3 aparte) | 16.384 tokens; 2.000 residuos | Igual, con RL adicional mediante GRPO | OpenMDW 1.1 | Hugging Face y GitHub |
| GO-GPT (wanglab/gogpt-v2) | no disponible | no disponible | Prediccion de terminos GO | no disponible | Hugging Face |
| ESM3 open small | 1,4 x 10^9 | no disponible | Codificador de proteinas (componente del modelo) | MIT | Hugging Face |

La comparacion con modelos de proposito general del mismo tamano no resulta pertinente: BioReason-Pro 2 esta especializado en anotacion funcional de proteinas y su evaluacion debe hacerse frente a herramientas de la misma tarea, para las que no se dispone de cifras publicadas en la informacion consultada.

## Limitaciones y advertencias

- Es un lanzamiento de investigacion inicial: las salidas son hipotesis para revision experta y validacion experimental, no anotaciones verificadas.
- No debe usarse para decisiones clinicas, diagnosticas ni de atencion al paciente.
- Solo soporta ingles como idioma.
- Las proteinas de mas de 2.000 residuos se truncan, lo que puede degradar la prediccion en secuencias largas.
- La ventana de contexto textual esta limitada a 16.384 tokens.
- El encoder ESM3 open small no se incluye en el checkpoint y debe descargarse por separado, lo que anade una dependencia de despliegue.
- Riesgo de alucinacion inherente a los modelos generativos: la traza de razonamiento puede contener justificaciones plausibles pero incorrectas, por lo que requiere verificacion.
- No se documentan en la informacion disponible sesgos especificos ni evaluaciones de robustez.
- La licencia OpenMDW 1.1 permite uso comercial segun la model card, pero conviene revisar los terminos completos y las notas de terceros (THIRD_PARTY_NOTICES.md) antes de desplegar en produccion.
- El proyecto no acepta contribuciones externas en el momento de la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/BioReason-Pro-2-9B-SFT
- Checkpoint RL: https://huggingface.co/nvidia/BioReason-Pro-2-9B-RL
- Repositorio de codigo: https://github.com/NVIDIA-BioNeMo/BioReason-Pro-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1.1/
- Dataset de entrenamiento: https://huggingface.co/datasets/wanglab/bioreason-pro-v2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia Apache 2.0 del backbone: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Encoder ESM3 open small: https://huggingface.co/biohub/esm3-sm-open-v1
- GO-GPT: https://huggingface.co/wanglab/gogpt-v2
- Paper GRPO (Shao et al., 2024): https://arxiv.org/abs/2402.03300
- Entrenador SkyRL: https://github.com/NovaSky-AI/SkyRL
