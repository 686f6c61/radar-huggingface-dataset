# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2

## Resumen
`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2` es un checkpoint de texto publicado en Hugging Face por el usuario `sanggusti`, aparentemente derivado de una familia Qwen 3.5 de 2B de parametros y ajustado mediante SFT (supervised fine-tuning) con la libreria TRL. El nombre del repositorio sugiere un experimento de ajuste fino orientado a GSM8K (problemas matematicos de nivel escolar) bajo una configuracion denominada `bjn-s01c_language_medium` y una ronda `r2`, aunque el autor no documenta la receta.

La model card es la plantilla autogenerada de Hugging Face y no contiene informacion sustantiva: todos los campos relevantes figuran como "More Information Needed". No hay datos publicados sobre datos de entrenamiento, hiperparametros, evaluacion, licencia ni idiomas. El modelo es relevante unicamente como artefacto experimental de bajo perfil (0 descargas, 0 likes en el momento de la consulta) y no como una opcion lista para produccion.

El repo ocupa 3.9 GB en formato safetensors, lo que es coherente con pesos en precision de 16 bits para un modelo de ~2B de parametros, pero el dato no esta confirmado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text` segun tags); detalles no disponibles |
| Parametros totales | No disponible (el nombre sugiere ~2B; el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura base es un transformer de texto identificado por el tag `qwen3_5_text`, presuntamente de la familia Qwen 3.5 en tamano 2B. No se dispone de informacion sobre numero de capas, dimensiones, mecanismo de atencion, uso de atencion lineal o decodificacion especulativa.

El entrenamiento declarado es SFT (supervised fine-tuning) mediante TRL, segun los tags `trl` y `sft` y el sufijo `-sft-r2` del identificador. No se especifican el dataset, el numero de tokens, la composicion, ni si hubo RLHF, DPO u otras etapas posteriores. El nombre `gsm8k-bjn-s01c_language_medium` sugiere un ajuste orientado a GSM8K, pero no hay documentacion que lo confirme.

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Razonamiento aritmetico de nivel escolar, presumiblemente por el ajuste sobre GSM8K, aunque no hay evaluacion publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Evaluacion academica de ajuste fino: usar el checkpoint como referencia en experimentos que comparen recetas SFT sobre Qwen 3.5 2B en tareas de aritmetica tipo GSM8K.
- Reproduccion de experimentos: cargar el modelo con `transformers` y comparar sus salidas frente al modelo base para medir el efecto del SFT.
- Prototipado de asistentes matematicos de bajo coste: en caso de que el ajuste funcione, servir como base para un tutor de problemas aritmeticos en entornos de investigacion.
- Generacion de datos sinteticos: emplear el modelo para producir soluciones paso a paso de problemas de matematicas que alimenten otros pipelines de entrenamiento.
- Pruebas de infraestructura de despliegue: validar pipelines con vLLM, TGI o llama.cpp usando un checkpoint pequeno antes de escalar a modelos mayores.
- Analisis de deriva tras SFT: estudiar si el ajuste sobre GSM8K degrada capacidades generales del modelo base, comparando respuestas en dominios ajenos a matematicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~2B en fp16 requiere del orden de 4-5 GB de VRAM, y en cuantizacion de 4 bits del orden de 1,5-2 GB, pero estos valores son estimaciones basadas en el tamano del repo (3.9 GB) y no en datos del autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores en fp16, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: probablemente si, en tarjetas con 6 GB o mas en fp16 y con 4 GB o mas en cuantizacion de 4 bits, aunque no confirmado.
- Opciones de despliegue: `transformers` (libreria declarada). vLLM, llama.cpp, Ollama o TGI no estan verificados para este checkpoint concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2` | ~2B (no verificado) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen 3.5 2B base (familia referenciada) | ~2B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros checkpoints SFT de Qwen 2B para GSM8K | ~2B | No disponible | Variable | Hugging Face |

La comparativa detallada no esta disponible porque el autor no publica metricas ni especificaciones. Cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias
- Model card sin documentar: todos los campos relevantes figuran como "More Information Needed", lo que impide evaluar el modelo con rigor.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el modelo base.
- Riesgo de alucinacion: no evaluado; los modelos ajustados solo con SFT sobre un dominio estrecho (GSM8K) suelen degradar su comportamiento fuera de ese dominio.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Checkpoint experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- El ajuste sobre GSM8K puede provocar sobreajuste al formato de soluciones aritmeticas y reducir la calidad en conversaciones generales.
- No se ha verificado el numero real de parametros ni la arquitectura exacta; el nombre del repo sugiere Qwen 3.5 2B pero no lo confirma.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2
- Paper de TRL/impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
