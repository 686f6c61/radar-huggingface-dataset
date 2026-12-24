# Sorihon/Infinite-Horizon-26B-A4B

## Resumen

Infinite-Horizon-26B-A4B es un modelo de lenguaje multimodal (imagen-texto a texto) publicado por el usuario Sorihon en Hugging Face. No es un modelo entrenado desde cero, sino un merge de seis modelos derivados de la familia Gemma 4 de 26B, creado con la herramienta mergekit mediante el metodo de fusion Karcher Mean. El resultado hereda la arquitectura y el tokenizador de Gemma 4, con 26.544.133.710 parametros totales y un sufijo "A4B" que indica una arquitectura de mezcla de expertos con aproximadamente 4B de parametros activos por token.

El modelo esta orientado a generacion de texto creativo y roleplay, a juzgar por los nombres y la naturaleza de los modelos fusionados: Erebus-RP-Engine, Wicked-Stuff, StyleTune-V2, fiction-bf16 y dos variantes de "memorias" (Lunar-Memories-V2 e Intense-Memories) del propio autor. La fusion busca combinar estilos de escritura, capacidades de seguimiento de personaje y coherencia narrativa en un unico checkpoint.

Su relevancia es limitada pero concreta: sirve como ejemplo de composicion de modelos mediante merge avanzado (Karcher Mean sobre la variedad de pesos) dentro del ecosistema Gemma 4, y como opcion para experimentacion en generacion creativa con entrada multimodal. El repositorio pesa 53,1 GB, con pesos en safetensors en precision bfloat16, y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con mezcla de expertos (MoE), segun la nomenclatura A4B y la familia base |
| Parametros totales | 26.544.133.710 |
| Parametros activos | no disponible (el sufijo A4B sugiere aproximadamente 4B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan cuantizaciones GGUF o GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, dtype bfloat16) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion de pesos, no de un entrenamiento adicional. Se construyo con mergekit aplicando el metodo Karcher Mean, una generalizacion del promedio de pesos que opera sobre la variedad geometrica de los parametros, con `dtype: bfloat16`. Los seis modelos fusionados con ponderacion uniforme (no se especifican pesos por modelo en la configuracion YAML) son: ReadyArt/Wicked-Stuff-26B-A4B-Final, Sorihon/Lunar-Memories-V2-26B-A4B, Sorihon/Intense-Memories-26B-A4B, Naphula/Erebus-RP-Engine-26B-A4B, Gryphe/Gemma-4-26B-A4B-StyleTune-V2 y electroglyph/gemma4-26b-fiction-bf16.

Al tratarse de un merge, no hay datos de entrenamiento, corpus, tokens procesados ni etapas de RLHF o DPO propios de este checkpoint. La arquitectura subyacente es la de Gemma 4 en su variante de 26B con MoE y capacidad multimodal (pipeline image-text-to-text), pero la informacion proporcionada no detalla el numero de capas, dimensiones ocultas, mecanismos de atencion ni la composicion del dataset original. La innovacion tecnica destacable es el uso del metodo Karcher Mean frente a merges lineales o SLERP, que en teoria preserva mejor la geometria de los espacios de pesos al combinar seis modelos.

## Capacidades

- Generacion de texto y narrativa creativa, orientada a ficcion y roleplay por el perfil de los modelos fuente.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), heredado de la familia Gemma 4.
- Seguimiento de personaje y coherencia de estilo, objetivo de los checkpoints de "StyleTune" y "RP-Engine".
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion; se asume lo heredado de Gemma 4 sin datos concretos.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Escritura creativa interactiva: el modelo puede usarse como backend de una interfaz de chat para generar ficcion o narrativa por capitulos, aprovechando la fusion de estilos de los seis checkpoints de ficcion y style tuning.
- Roleplay y juegos de texto: los checkpoints de "Memories" y "RP-Engine" sugieren capacidad para mantener personajes con memoria de sesion dentro de la ventana de contexto, adecuado para simuladores conversacionales.
- Generacion narrativa asistida con imagenes: al aceptar entrada image-text-to-text, puede utilizarse para escribir descripciones o continuaciones de escenas a partir de una imagen de referencia.
- Fine-tuning de estilo como base: el checkpoint fusionado puede servir como punto de partida para ajustes finos adicionales sobre un estilo concreto, ya que combina multiples lineas estilisticas en un solo conjunto de pesos.
- Experimentacion en investigacion de merges: util como caso de estudio para evaluar el metodo Karcher Mean frente a otras tecnicas de fusion de modelos MoE.
- Prototipado de asistentes conversacionales conusal no critico: para demos locales y pruebas de concepto donde no se requiere licencia comercial explicita ni garantias de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: los pesos ocupan aproximadamente 53 GB (26,5B parametros x 2 bytes), por lo que se necesitan al menos 60-64 GB de VRAM para cargar el modelo completo sin cuantizar; en cuantizacion no se ofrecen datos.
- GPU recomendadas: A100 80GB, H100 80GB o dos GPU de 48 GB en paralelo para bfloat16.
- Cabe en GPU de consumo: no en bfloat16 en una unica RTX 4090 (24 GB); requeriria cuantizacion (no publicada en el repo) o descarga en offload a RAM/CPU.
- Opciones de despliegue: transformers (libreria declarada), compatible con endpoints; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sorihon/Infinite-Horizon-26B-A4B | 26,5B totales (MoE, ~4B activos por sufijo) | no disponible | no disponible | Hugging Face, 0 descargas |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B (A4B) | no disponible | no disponible | Hugging Face (fuente del merge) |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B (A4B) | no disponible | no disponible | Hugging Face (fuente del merge) |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B (A4B) | no disponible | no disponible | Hugging Face (fuente del merge) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: al no declararse licencia, no hay seguridad juridica para uso comercial; debe consultarse el repositorio antes de desplegar.
- Modelo derivado de roleplay y ficcion: los sesgos estilisticos y de contenido de los checkpoints fuente (tematica adulta o de ficcion oscura en algunos nombres como "Wicked-Stuff" o "Erebus-RP-Engine") pueden trasladarse al modelo final; requiere filtrado y evaluacion de contenido en produccion.
- Riesgo de alucinacion: sin benchmarks publicados ni evaluaciones de fidelidad, no hay evidencia de control de alucinaciones; en tareas de hechos es prudente no confiar en su salida sin verificacion.
- Sin datos de idioma: no se confirma soporte multilingue ni calidad en castellano.
- Merge sin evaluacion: la fusion Karcher Mean de seis modelos puede degradar capacidades de razonamiento o codigo presentes en las fuentes; no hay ablacion ni comparativa publicada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Contexto desconocido: no se puede planificar memoria o longitud de conversacion sin confirmar la ventana real del modelo base.
- Pesos de 53 GB en bfloat16: el despliegue exige hardware de gama alta o cuantizacion que no esta publicada en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Sorihon/Infinite-Horizon-26B-A4B
- mergekit: https://github.com/cg123/mergekit
- Paper del metodo Karcher Mean: https://arxiv.org/abs/2603.04972
- Modelo base: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Modelo base: https://huggingface.co/electroglyph/gemma4-26b-fiction-bf16
- Modelo base: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- Modelo base: https://huggingface.co/Sorihon/Intense-Memories-26B-A4B
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
