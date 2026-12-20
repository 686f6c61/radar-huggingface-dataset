# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO, *Kahneman-Tversky Optimisation*) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de *native preference tuning* en el que se entrena el modelo con datos de preferencias en lengua sundanés (`su`), un idioma de bajos recursos, con el objetivo de mejorar el razonamiento aritmetico de nivel escolar (GSM8K) en dicho idioma sin degradar el rendimiento en ingles.

El modelo se distribuye como adaptador LoRA combinado con el modelo base, en formato `safetensors` y libreria `transformers`, con licencia MIT. Su relevancia radica en que documenta de forma reproducible un experimento de ajuste por preferencias sobre un modelo de 2B parametros en un idioma de bajos recursos, con evaluacion comparativa frente al base tanto en sundanés como en ingles.

El repositorio ocupa 3,9 GB e incluye el adaptador y los pesos asociados. El entrenamiento se realizo sobre 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` durante 3 epocas con LoRA de rango 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B; adaptador LoRA sobre modulos lineales) |
| Parametros totales | No disponible (el modelo base es de 2B; el adaptador LoRA no reporta recuento verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`); evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parametros. Sobre el se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo `all-linear` (incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` y `out_proj`). El ajuste se realiza con la funcion de perdida KTO (`loss_type: kto`), un metodo de optimizacion por preferencias derivado de la teoria prospectiva, con `beta` 0,1.

El entrenamiento usa un batch efectivo de 4 (batch por dispositivo 2, acumulacion de gradientes 2), tasa de aprendizaje 5e-6 con scheduler coseno, warmup del 3 %, 3 epocas, `max_length` 3072 y `train_on_inputs: True`. Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0...`), con 345 filas y cobertura 0,345. La semilla es 44 y la configuracion de serie es `s01c_language_medium`.

## Capacidades

- Generacion de texto conversacional en sundanés e ingles.
- Razonamiento aritmetico de nivel escolar (GSM8K) en sundanés, con mejora de +6,52 puntos de precision frente al base.
- Mantenimiento del rendimiento en ingles (+0,23 puntos frente al base), lo que sugiere que el ajuste no degrada significativamente la capacidad en ese idioma.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al sundanés y al ingles segun la evaluacion reportada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion academica en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar metodos KTO frente a otros esquemas en sundanés, con datos y semillas documentados.
- Evaluacion comparativa de modelos multilingues: permite medir el impacto de un ajuste LoRA especifico en un idioma de bajos recursos frente al modelo base en el mismo split de GSM8K.
- Prototipado de tutoria matematica en sundanés: el modelo puede resolver problemas aritmeticos de nivel escolar en dicho idioma, util en contextos educativos locales de prueba.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores para tareas especificas en sundanés.
- Estudio de regresion entre idiomas: util para analizar si el ajuste en un idioma de bajos recursos afecta al rendimiento en ingles, gracias a la evaluacion dual reportada.
- Generacion de texto en entornos de recursos limitados: el modelo base de 2B parametros permite despliegue en hardware modesto, aunque no se han publicado requisitos de VRAM especificos.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (principal), decodificacion con temperatura 0,0 y maximo 2048 tokens. Intervalos de confianza Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 |
| su | Checkpoint KTO nativo | 0,3093 [0,285; 0,335] | 1319 | 0,2441 | +6,52 |

El delta se expresa en puntos de precision (checkpoint menos base). El modelo mejora de forma notable en sundanés y mantiene el rendimiento en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 2B parametros; el repositorio ocupa 3,9 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el modelo usa la libreria `transformers` y el tag `endpoints_compatible`; no se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia reportado es el modelo base `Qwen/Qwen3.5-2B`, frente al cual se mide el delta de precision en las tablas de evaluacion.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision en sundanés limitada: la precision reportada es de 0,3093, lo que indica que aun comete errores frecuentes en GSM8K en ese idioma.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; al ser un modelo de generacion de texto, el riesgo existe pero no esta cuantificado.
- Limitaciones de contexto: la longitud de contexto del modelo base no se detalla; el entrenamiento uso `max_length` 3072.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial segun la informacion disponible.
- Cobertura de datos de entrenamiento: solo 345 filas con cobertura 0,345, lo que limita la generalizacion del ajuste.
- Caveat para produccion: el checkpoint esta pensado para investigacion; no se han publicado pruebas de robustez ni de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef`
- Dataset de evaluacion en sundanés: `sanggusti/gsm8k-su@f1708e79`
- Configuracion de serie: `configs/series/s01c_language_medium.yaml`
- Ledger del estudio: `docs/experiments.md` seccion 3
