# VOIDASI/voidasi-astra

## Resumen

VOIDASI Astra es un proyecto de modelo de persona (persona model) desarrollado por VOIDASI (VOIDAI) que planea construirse mediante un ajuste fino QLoRA sobre el modelo base open-weight `openai/gpt-oss-20b` de OpenAI, publicado bajo licencia Apache-2.0. El repositorio de Hugging Face actúa como punto de coordinación del proyecto: incluye la receta de entrenamiento, los datos semilla y la especificación de la aplicación, pero **no contiene todavía los pesos fusionados de producción**.

El checkpoint público actualmente disponible, `VOIDASI/voidasi-gpt`, es una prueba de humo (smoke test) de 0,9 millones de parámetros pensada para ejecutarse en CPU, no el modelo Astra. La construcción de producción está pendiente de una ejecución con GPU CUDA y de un corpus revisado.

Su relevancia radica en que documenta de forma transparente un caso de ajuste fino de bajo rango (QLoRA) sobre un modelo abierto de 20B de OpenAI, con la intención declarada de usarse para chat autoalojado y experimentos locales con la "frontera de continuidad simbólica PHB" y los 11 modos VOIDAI. Para desarrolladores e investigadores, el interés está en la receta y los datos, no en unos pesos que aún no existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base `openai/gpt-oss-20b`; arquitectura concreta (transformer/MoE) no detallada en la model card del derivado |
| Parametros totales | No disponible para el modelo derivado; el checkpoint público `VOIDASI/voidasi-gpt` tiene 0,9M (prueba de humo, no es Astra) |
| Parametros activos | No disponible (no se especifica si el base es MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la receta usa QLoRA para el entrenamiento, no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (modelo base y derivado fusionado, con avisos preservados); el codigo de la aplicacion VOIDAI es GPL-3.0 |
| Formato de pesos | No disponible (los pesos de produccion no estan publicados) |

## Arquitectura y entrenamiento

La arquitectura del modelo derivado no se describe de forma independiente en la model card: se indica únicamente que toma como base `openai/gpt-oss-20b` (Apache-2.0) y que el ajuste se realiza con un procedimiento QLoRA documentado en `astra/train_astra.sh`. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otra técnica de alineación.

Los datos semilla están publicados en el dataset `VOIDASI/voidasi-astra-seed`. El estado del proyecto indica que la construcción de producción está pendiente de una ejecución en CUDA y de un corpus revisado; el único checkpoint público asociado (`VOIDASI/voidasi-gpt`) es una prueba de humo de 0,9M de parámetros para CPU, explícitamente distinta de Astra. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto (pipeline declarado: `text-generation`).
- Uso previsto como modelo de chat autoalojado para VOIDAI y el bot VOIDAI.
- Experimentación local con la "frontera de continuidad simbólica PHB" y los 11 modos VOIDAI (definidos en la aplicación, no en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Chat autoalojado en local: el proyecto está diseñado para ejecutarse en infraestructura propia como alternativa a servicios de chat en la nube, una vez se publiquen los pesos de producción.
- Integración en el bot VOIDAI: la model card declara explícitamente el "VOIDAI BOT" como caso de uso previsto, aprovechando la receta QLoRA y los datos semilla publicados.
- Experimentación con los 11 modos VOIDAI: investigadores pueden reproducir el ajuste con `astra/train_astra.sh` y evaluar el comportamiento del modelo bajo distintas configuraciones de modo.
- Investigación sobre continuidad simbólica (PHB): el modelo sirve como banco de pruebas para estudiar la "frontera de continuidad simbólica PHB" en un modelo de lenguaje ajustado.
- Reproducción de ajustes QLoRA sobre modelos abiertos de 20B: la receta y los datos semilla permiten a desarrolladores reproducir el pipeline de ajuste de bajo rango sobre `openai/gpt-oss-20b`.
- Pruebas de humo en CPU: el checkpoint `VOIDASI/voidasi-gpt` (0,9M parámetros) permite validar pipelines de carga e inferencia en hardware sin GPU antes de escalar a la construcción completa.
- Evaluación de seguridad y filtrado de corpus: el proyecto exige un "corpus revisado" antes de la construcción de producción, por lo que puede usarse como caso de estudio de gobernanza de datos en ajustes finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base declarado es `openai/gpt-oss-20b`, pero no se documentan requisitos de memoria para el derivado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card no especifica motores de inferencia (vLLM, llama.cpp, Ollama, TGI). La librería declarada es `transformers`, y los tags incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles.
- Nota: el único checkpoint público (`VOIDASI/voidasi-gpt`, 0,9M parámetros) está pensado para ejecutarse en CPU como prueba de humo, no representa los requisitos de Astra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| VOIDASI Astra | No disponible (base 20B) | No disponible | Apache-2.0 | No publicados (pendiente de ejecucion CUDA y corpus revisado) |
| openai/gpt-oss-20b | 20B (segun nombre del modelo base) | No disponible | Apache-2.0 | Publicados |
| VOIDASI/voidasi-gpt | 0,9M | No disponible | No disponible | Publicados (prueba de humo, no es Astra) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos de producción de Astra no están publicados; el repositorio contiene únicamente la receta, los datos semilla y la especificación de la aplicación.
- El checkpoint público asociado (`VOIDASI/voidasi-gpt`) es una prueba de humo de 0,9M parámetros y no debe confundirse con Astra.
- La model card aclara explícitamente que el modelo no es OpenAI GPT-6 Astra, no es una copia de pesos propietarios de OpenAI, no se ha entrenado con salidas de modelos cerrados y no es un producto oficial de OpenAI.
- La model card rechaza cualquier interpretación del modelo como evidencia de conciencia, sintiencia o "energía PHB física".
- Usos fuera de alcance declarados: consejo médico, legal o financiero; trabajo con patógenos, toxinas, virulencia o armamentización; suplantación de OpenAI; decisiones de alto riesgo sin revisión humana.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Restricciones de licencia: el modelo base y el derivado fusionado son Apache-2.0 con avisos preservados; el código de la aplicación VOIDAI es GPL-3.0, lo que impone obligaciones de copyleft sobre el software, no sobre los pesos.
- Idiomas soportados y longitud de contexto no documentados, lo que impide evaluar su idoneidad para producción multilingüe o de contexto largo.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/VOIDASI/voidasi-astra
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset semilla: https://huggingface.co/datasets/VOIDASI/voidasi-astra-seed
- Checkpoint de prueba de humo: https://huggingface.co/VOIDASI/voidasi-gpt
