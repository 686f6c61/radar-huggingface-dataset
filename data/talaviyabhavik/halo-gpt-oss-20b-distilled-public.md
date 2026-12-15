# talaviyabhavik/halo-gpt-oss-20b-distilled-public

## Resumen

Halo GPT-OSS-20B distilled public es un adaptador LoRA de rango 8 entrenado sobre el modelo base openai/gpt-oss-20b, publicado por el usuario talaviyabhavik bajo el identificador `talaviyabhavik/halo-gpt-oss-20b-distilled-public`. Se trata de un adaptador de destilación y ajuste fino supervisado (SFT) orientado a tareas de programación y diseño de sistemas, generado dentro de una ejecución denominada Halo (`distill-20261208T141146490582Z`) que aplica las matrices LoRA únicamente a las proyecciones query y value del modelo base.

El adaptador se entrenó continuando el ajuste fino supervisado desde un adaptador previo de programación y diseño de sistemas, utilizando 500 demostraciones de profesor aceptadas por evaluadores de Daytona. El SFT inicial incluyó filas sintéticas no revisadas. El modelo se distribuye con licencia Apache 2.0 y está pensado para cargarse junto al modelo base fijado en la revisión `6cee5e81ee83917806bbde320786a8fb61efebee` en un runtime que soporte adaptadores LoRA de GPT-OSS.

Su relevancia es limitada pero informativa: el autor publica métricas de evaluación explícitas y un informe de procedencia, lo que permite auditar el resultado real del adaptador. Los resultados reportados son bajos: 3 de 479 ensayos puntuados en SWE-bench Verified y 0 de 23 en Terminal-Bench, con 29 ensayos adicionales terminados en error y sin resultado base emparejado ni pass@1 seguro medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 8) sobre transformer GPT-OSS-20B; matrices aplicadas a proyecciones query y value |
| Parametros totales | No disponible (el adaptador LoRA de rango 8 sobre query y value es un subconjunto reducido del modelo base de 20B; el tamaño exacto del adaptador no se indica) |
| Parametros activos | No disponible (el modelo base GPT-OSS-20B es MoE, pero la model card no detalla el número de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PEFT) |
| Modelo base | openai/gpt-oss-20b (revisión 6cee5e81ee83917806bbde320786a8fb61efebee) |
| SHA-256 de pesos | 25b35dd59a3bf223a69548f22487f42589aa5f3c797ab52f51359d0e7f4952ac |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones query y value del modelo base openai/gpt-oss-20b. No se modifica el resto del modelo: la inferencia requiere cargar el base fijado en la revisión indicada y superponer el adaptador en un runtime compatible con LoRA de GPT-OSS. El entrenamiento consistió en un ajuste fino supervisado (SFT) continuado desde un adaptador previo de programación y diseño de sistemas, usando 500 demostraciones de profesor aceptadas por evaluadores de Daytona. El SFT inicial había incluido filas sintéticas no revisadas.

No se documentan en la información disponible datos sobre número total de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El informe de procedencia y evaluación enlazado en la model card es la única fuente adicional declarada.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Programación y diseño de sistemas, según los tags `coding` y la descripción del adaptador.
- Destilación de demostraciones de profesor (tag `distillation`).
- Capacidad de ajuste fino adicional mediante PEFT/LoRA sobre el modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Experimentación con adaptadores LoRA sobre GPT-OSS-20B: el adaptador sirve como ejemplo reproducible de un ajuste fino de rango 8 sobre query y value, útil para validar flujos de carga de LoRA en runtimes compatibles con GPT-OSS.
- Auditoría de pipelines de post-entrenamiento: el informe de procedencia y las métricas publicadas permiten estudiar cómo se documenta un proceso de SFT continuado con evaluadores externos (Daytona) y qué nivel de transparencia es alcanzable.
- Investigación sobre destilación con demostraciones de profesor: las 500 demostraciones aceptadas por evaluadores constituyen un caso de estudio sobre destilación supervisada de bajo presupuesto.
- Evaluación comparativa de adaptadores de código: el adaptador puede usarse como línea base negativa o de referencia en experimentos de SWE-bench Verified y Terminal-Bench, dado que el autor publica resultados puntuados.
- Reproducción de experimentos de ajuste fino: el SHA-256 de los pesos y la revisión fijada del base permiten reproducir exactamente la carga del adaptador en un entorno controlado.
- Docencia y formación en PEFT: el adaptador ilustra el flujo completo de creación, publicación y evaluación de un LoRA de rango 8 con licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| SWE-bench Verified | 3 de 479 ensayos puntuados | Evaluación expandida; sin resultado base emparejado; pass@1 seguro no medido |
| Terminal-Bench (coding) | 0 de 23 ensayos puntuados | Evaluación expandida |
| Ensayos con error | 29 | Terminaron en error durante la evaluación expandida |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Depende del modelo base openai/gpt-oss-20b (20B parámetros) y de la cuantización elegida; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantización.
- Opciones de despliegue: la model card indica que debe cargarse con el modelo base fijado en un runtime que soporte adaptadores LoRA de GPT-OSS. No se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo GPT-OSS-20B distilled public | Adaptador LoRA rango 8 sobre GPT-OSS-20B | No disponible (base 20B) | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| openai/gpt-oss-20b | Modelo base MoE | 20B (activos no disponibles en esta ficha) | No disponible | No disponible en esta ficha | Hugging Face (modelo base referenciado) |
| Adaptadores LoRA de código sobre modelos de 20B | Adaptadores PEFT | Variable | Variable | Variable | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento muy bajo en las evaluaciones publicadas: 3 de 479 en SWE-bench Verified y 0 de 23 en Terminal-Bench, con 29 ensayos en error.
- No existe resultado base emparejado ni pass@1 seguro medido, por lo que no se puede atribuir mejora alguna al adaptador frente al modelo base.
- El SFT inicial incluyó filas sintéticas no revisadas, lo que introduce riesgo de calidad y sesgo en los datos de entrenamiento.
- El adaptador solo modifica las proyecciones query y value con rango 8, lo que limita la capacidad de cambio de comportamiento respecto al base.
- Requiere cargar el modelo base en la revisión exacta `6cee5e81ee83917806bbde320786a8fb61efebee` y un runtime compatible con LoRA de GPT-OSS; no se documentan alternativas de despliegue.
- Idiomas soportados, contexto y cuantizaciones no documentados: no se puede garantizar comportamiento multilingüe ni ventanas de contexto concretas.
- Riesgo de alucinación no evaluado en la información disponible.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base openai/gpt-oss-20b tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes y tamaño de 0.0 GB reportado: la disponibilidad y el contenido real del repositorio deben verificarse antes de su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/talaviyabhavik/halo-gpt-oss-20b-distilled-public
- Informe de procedencia y evaluación: https://github.com/imnotdev25/halo-post-training-report
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
