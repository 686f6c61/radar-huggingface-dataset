# RenaissanceLabsEU/gemma-4-12b-sv-hemma-v0.1

## Resumen

Hemma es un ajuste fino supervisado (SFT) del modelo Gemma 4 12B instruct de Google, desarrollado por RenaissanceLabsEU para mejorar el rendimiento en sueco. El checkpoint aplica la receta `hemma-sv-sft-v0.2` sobre los pesos cuantizados a 4 bits de `mlx-community/gemma-4-12B-it-4bit` mediante QLoRA de 4 bits con la libreria `mlx-lm`, y el resultado se distribuye como pesos MLX fusionados listos para ejecutar en Apple Silicon.

El modelo resuelve un problema concreto: los modelos multilingues de proposito general suelen tener un rendimiento desigual en sueco, especialmente en fenomenos gramaticales finos y en registro formal (klarspråk). Hemma mejora la puntuacion en Sv-BLiMP del 87,5% al 95,3% y reduce la perdida de validacion de 4,319 a 1,059, manteniendo el conocimiento factual del modelo base.

Es relevante por su eficiencia: el entrenamiento completo se ejecuto en aproximadamente 1 hora y 40 minutos en un unico MacBook con chip Apple M5 y 32 GB de memoria unificada, con solo 21,86 millones de parametros entrenables (0,184% del total). Con 11.907.350.272 parametros y licencia Apache 2.0, es un ejemplo practico de post-entrenamiento de bajo coste para una lengua concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante `gemma4_unified`), ajuste LoRA sobre pesos base |
| Parametros totales | 11.907.350.272 (11,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX), pesos fusionados; adaptadores LoRA sin fusionar en `adapters/` |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 4 bits); adaptadores LoRA en `adapters.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer de la familia Gemma 4 en su variante `gemma4_unified`, cuantizado a 4 bits por la comunidad MLX. Sobre esa base se aplico QLoRA de 4 bits con `mlx-lm`: rango 16, escala 32, dropout 0,05, aplicado a las 16 capas superiores, con 21,86 millones de parametros entrenables (0,184% del total). El entrenamiento uso 2.000 pasos, 679,9k tokens supervisados, `batch_size=1`, acumulacion de gradiente de 8 pasos, tasa de aprendizaje 1e-5 con decaimiento coseno y 100 pasos de calentamiento, enmascaramiento del prompt y checkpointing de gradiente.

El dataset `RenaissanceLabsEU/hemma-sv-sft-v0.2` contiene 27.119 filas con licencias abiertas (CC0, CC BY 4.0 y Apache 2.0), estrictamente disjuntas de los conjuntos de evaluacion `Tarnyd/sv-blimp` y `liu-nlp/swedish-facts-v1`. No se menciona en la informacion disponible el uso de RLHF o DPO; se trata de un SFT supervisado. El entrenamiento se ejecuto en un unico Apple M5 con 32 GB de memoria unificada, a unos 115 tokens por segundo, en aproximadamente 1 hora y 40 minutos.

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con registro formal mejorado (klarspråk).
- Razonamiento y respuesta a preguntas; el modelo base conserva sus capacidades generales.
- Generacion de codigo con comentarios en sueco limpio, segun la evaluacion cualitativa del autor.
- Dominio de 16 fenomenos gramaticales del sueco evaluados en Sv-BLiMP (95,3% de acierto).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a sueco e ingles segun la model card.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco con registro formal y gramatica correcta, adecuado para empresas que operan en el mercado sueco y necesitan respuestas naturales.
- Generacion de documentacion administrativa: la mejora en klarspråk lo hace util para redactar textos publicos y comunicaciones oficiales en sueco con estilo claro.
- Asistencia a la redaccion tecnica: genera comentarios de codigo y documentacion en sueco limpio, lo que facilita proyectos de desarrollo con equipos suecos.
- Educacion y tutoria linguistica: responde preguntas sobre gramatica y hechos en sueco, util para plataformas de aprendizaje del idioma.
- Prototipado local en Apple Silicon: al ejecutarse con `mlx-lm` en un MacBook, sirve para desarrollo y pruebas sin depender de la nube.
- Investigacion en NLP sueco: proporciona un punto de partida reproducible para experimentos de post-entrenamiento de bajo coste con QLoRA.
- Traduccion y adaptacion de contenido entre sueco e ingles en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Gemma 4 12B base | Gemma 4 12B Hemma v0.1 | Delta |
|---|---:|---:|---:|
| Perdida de validacion (30 lotes, menor es mejor) | 4,319 (paso 1) | 1,059 (paso 2.000) | −3,260 |
| Sv-BLiMP (16 fenomenos gramaticales) | 56/64 (87,5%) | 61/64 (95,3%) | +7,8 pp |
| Swedish Facts (30 preguntas) | 2/30 (6,7%) | 2/30 (6,7%) | 0,0 pp |
| Cualitativo sueco y codigo | Fuerte | Klarspråk nativo, sin bucles degenerados, comentarios Python en sueco limpio | Mejora |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,8 GB en 4 bits; en memoria unificada de Apple Silicon se recomienda al menos 16 GB para inferencia comoda y 32 GB para margen.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4/M5) con memoria unificada; el entrenamiento se valido en un M5 de 32 GB.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon; para GPUs NVIDIA no se proporcionan pesos GGUF en este repo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con los pesos fusionados del directorio raiz; los adaptadores LoRA estan en `adapters/`.
- Latencia y throughput estimados: aproximadamente 115 tokens por segundo durante el entrenamiento en un M5 de 32 GB; no se proporcionan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Hemma v0.1 | 11,9 mil millones | No disponible | sv, en | Apache 2.0 | MLX 4 bits en Hugging Face |
| Gemma 4 12B it (base) | 11,9 mil millones | No disponible | Multilingue | Gemma (terminos de Google) | Multiples formatos |
| mlx-community/gemma-4-12B-it-4bit | 11,9 mil millones | No disponible | Multilingue | Gemma (terminos de Google) | MLX 4 bits |

No se dispone de datos de benchmarks comparativos con otros modelos ajustados al sueco en la informacion proporcionada.

## Limitaciones y advertencias

- El conocimiento factual en sueco no mejora: Swedish Facts se mantiene en 2/30 (6,7%), por lo que el modelo puede fallar en preguntas factuales sobre Suecia.
- Riesgo de alucinacion inherente al modelo base; el ajuste SFT no lo elimina.
- El ajuste se limita a las 16 capas superiores con rango 16, lo que puede dejar sin cubrir capacidades profundas del modelo.
- Solo se declaran sueco e ingles; el rendimiento en otros idiomas no esta garantizado.
- La licencia Apache 2.0 se declara en la model card, pero el modelo base Gemma tiene sus propios terminos de uso que conviene revisar antes de un despliegue comercial.
- Los pesos estan en formato MLX 4 bits; no se ofrecen GGUF ni safetensors para GPUs NVIDIA en este repositorio.
- La evaluacion es una micro-evaluacion (64 + 30 + 4 pruebas), no un conjunto de benchmarks estandar, por lo que los resultados deben interpretarse con cautela.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos; verificar la vigencia de los enlaces y del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/gemma-4-12b-sv-hemma-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/RenaissanceLabsEU/hemma-sv-sft-v0.2
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-12B-it-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Skill de entrenamiento: https://skills.renaissancelabs.eu/skill/train-at-home/
- Dataset de evaluacion Sv-BLiMP: https://huggingface.co/datasets/Tarnyd/sv-blimp
- Dataset de evaluacion Swedish Facts: https://huggingface.co/datasets/liu-nlp/swedish-facts-v1
