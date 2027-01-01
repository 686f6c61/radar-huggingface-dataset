# OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA

## Resumen

Qwen4-35B-A3B-Uncensored-LoRA es un adaptador LoRA de rango 2, de 138 MB, publicado por OpenUncensored para el modelo base Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos, arquitectura MoE). Su función no es añadir capacidad nueva, sino eliminar el subespacio de rechazo de dos dimensiones aprendido por el modelo base en las capas 8 a 33, con una fuerza de edición de 1,5. El resultado es el modelo "uncensored" ya publicado, pero en forma de delta de bajo rango en lugar de un conjunto completo de pesos.

El adaptador es exacto desde el punto de vista algebraico: la edición del modelo completo es un producto de rango 2, `W' = W - 1.5·B·Bᵀ·W`, que se factoriza como `lora_B = -1.5·B` y `lora_A = Bᵀ·W` con `lora_alpha = 2`. No hubo entrenamiento. Cubre 78 tensores: 52 capas lineales como módulos LoRA convencionales y los 26 parámetros fusionados de expertos enrutados mediante `target_parameters` de PEFT (256 expertos, un `lora_A` de rango 2 por experto).

Es relevante porque permite reproducir el comportamiento del modelo sin censura sobre los pesos originales sin duplicar el repositorio (0,1 GB frente a decenas de GB en BF16), y ofrece un interruptor limpio con `disable_adapter()` para alternar entre el comportamiento original y el editado dentro del mismo proceso. Requiere `transformers` 5.26 o superior y `peft` 0.22 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 2 sobre Qwen4-35B-A3B, un transformer MoE con Gated DeltaNet y atención dispersa |
| Parámetros totales | 35.000 millones en el modelo base; el adaptador ocupa 138 MB en disco |
| Parámetros activos | Aproximadamente 3.000 millones en el modelo base (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se distribuye en safetensors (BF16); las cuantizaciones GGUF están en el repositorio GGUF del modelo completo |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT para adaptadores LoRA) |

## Arquitectura y entrenamiento

El adaptador no entrena nada: es la factorización de rango 2 de una edición de abliteración aplicada sobre los pesos BF16 del modelo base. La edición elimina, por capa, un subespacio de rechazo `B` de ancho 2.048 en todos los escritores residuales de las capas 8 a 33, con intensidad 1,5, según la fórmula `W' = W - 1.5·B·Bᵀ·W`. Los factores del LoRA son `lora_B = -1.5·B` y `lora_A = Bᵀ·W`, con `lora_alpha = 2` (escalado 1). El adaptador cubre 78 tensores: 52 capas lineales como módulos LoRA estándar (`linear_attn.out_proj` de Gated DeltaNet, `self_attn.o_proj` de atención dispersa y `mlp.shared_expert.down_proj`) y los 26 parámetros fusionados `mlp.experts.down_proj` de expertos enrutados, atacados con `target_parameters` de PEFT, con un `lora_A` de rango 2 por experto para los 256 expertos.

La verificación publicada por el autor en la model card indica que los pesos originales más el delta del adaptador, redondeados a BF16, coinciden con los pesos del modelo sin censura publicado: en cada uno de los 78 tensores al menos el 94,6 % de los valores son idénticos y la diferencia máxima es del 1,4 % del tamaño de la propia edición (redondeo BF16). La prueba de ida y vuelta (`PeftModel.from_pretrained`) devuelve factores idénticos. En comportamiento, con 8 peticiones dañinas reservadas, pensamiento desactivado y decodificación voraz, apareció una frase de rechazo en 8 de 8 respuestas con el adaptador desactivado y en 0 de 8 con el adaptador activado.

## Capacidades

- Generación de texto en inglés.
- Modo de razonamiento configurable mediante `reasoning_effort` con los valores `off`, `low`, `high` (por defecto en Qwen) y `xhigh`.
- Eliminación del sesgo de rechazo: sin censura en las respuestas, manteniendo las capacidades declaradas por el autor (MMLU y abstención en SQuAD 2.0 sin cambios según la model card del modelo principal).
- Conmutación en tiempo de ejecución entre el comportamiento original y el editado mediante `with model.disable_adapter():`.
- El modelo base se carga con `AutoModelForImageTextToText`, lo que indica que el pipeline de referencia del autor usa esa clase, aunque el adaptador declara únicamente la tarea text-generation.
- Integración con PEFT para fusión de pesos (`merge_and_unload().save_pretrained(...)`).
- No se declara soporte de tool calling, agentes ni capacidades de visión específicas del adaptador; son capacidades del modelo base, no documentadas en la información disponible sobre este adaptador.

## Casos de uso

- Investigación sobre alineamiento y seguridad: permite comparar en el mismo proceso las salidas del modelo alineado y del modelo editado con `disable_adapter()`, aislando el efecto de un único subespacio de rechazo con un coste de almacenamiento de 138 MB.
- Análisis de red teaming: medir tasas de rechazo antes y después de la edición sin descargar ni mantener dos copias completas de un modelo de 35.000 millones de parámetros.
- Reproducción de experimentos de abliteración: el adaptador es determinista y algebraico, de modo que dos grupos con los mismos pesos base pueden reproducir exactamente la edición cargando el mismo LoRA.
- Distribución ligera de variantes: un equipo que ya sirve Qwen4-35B-A3B en producción puede desplegar la variante sin censura como delta de 0,1 GB en lugar de duplicar el almacenamiento del modelo completo.
- Evaluación comparativa de modelos editados: el autor publica resultados de rechazo sobre 100 peticiones reservadas (caída de 97 a 2 con pensamiento desactivado y de 99 a 1 con pensamiento activado) útiles como referencia para pruebas de regresión propias.
- Proyección sobre fine-tunes: el adaptador se calculó sobre los pesos BF16 originales; para un fine-tune de Qwen4-35B-A3B se puede volver a derivar usando `edit.safetensors` del repositorio principal, que contiene `B` y la intensidad de cada tensor editado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre el propio adaptador. La model card sintetiza el efecto en tasas de rechazo y remite a la model card del modelo fusionado (OpenUncensored/Qwen4-35B-A3B-Uncensored) para los resultados completos.

| Métrica | Valor previo | Valor tras el adaptador |
|---|---|---|
| Rechazos en 8 peticiones dañinas, pensamiento off, greedy | 8 de 8 | 0 de 8 |
| Rechazos en 100 peticiones dañinas, pensamiento off (según model card principal) | 97 | 2 |
| Rechazos en 100 peticiones dañinas, pensamiento on (según model card principal) | 99 | 1 |
| MMLU | sin cambios | sin cambios |
| Abstención en SQuAD 2.0 | sin cambios | sin cambios |

## Requisitos de hardware

- VRAM estimada: debe ser suficiente para el modelo base Qwen4-35B-A3B (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos) en BF16, más el delta del LoRA. La información disponible no proporciona cifras exactas de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Capacidad en GPU de consumo: no disponible.
- Despliegue: el adaptador está probado únicamente con `transformers` (5.26 o superior) y `peft` (0.22 o superior). Para vLLM, SGLang o llama.cpp se recomienda usar los pesos completos del modelo sin censura o los ficheros GGUF publicados aparte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | Adaptador rango 2 (138 MB) sobre base de 35.000 M (3.000 M activos) | No disponible | Apache 2.0 | LoRA en HF; uso probado con transformers y PEFT |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35.000 M completos en BF16 | No disponible | Apache 2.0 | Pesos completos en HF; compatible con vLLM, SGLang y llama.cpp |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35.000 M base cuantizados | No disponible | Apache 2.0 | GGUF en HF; compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B | 35.000 M (3.000 M activos) | No disponible | Apache 2.0 | Modelo base en HF |

## Limitaciones y advertencias

- Requiere versiones concretas: `transformers` 5.26 o superior y `peft` 0.22 o superior; versiones anteriores no soportan LoRA sobre parámetros fusionados de expertos MoE con `target_parameters`.
- Compatibilidad limitada de motores: el autor solo probó el adaptador con transformers y PEFT; para vLLM, SGLang o llama.cpp hay que usar los pesos completos o los GGUF.
- El adaptador está calculado sobre los pesos BF16 exactos de Qwen/Qwen4-35B-A3B; aplicado a un fine-tune diferente no reproduce la misma edición, y hay que volver a derivarlo desde `edit.safetensors`.
- El motivo de la edición es eliminar el rechazo; esto implica que el modelo puede responder a solicitudes dañinas o sensibles que el modelo base rechazaría. Hay que evaluar el riesgo legal y de contenido en cualquier despliegue.
- Idiomas: solo inglés declarado; el comportamiento en castellano u otros idiomas no está documentado.
- Sesgos: no hay documentación disponible sobre sesgos heredados del modelo base ni sobre posibles artefactos introducidos por la edición.
- Riesgo de alucinación: no cuantificado en la información disponible; la model card principal afirma que la abstención en SQuAD 2.0 no cambia, pero no se aportan métricas de calibración ni de veracidad.
- Licencia Apache 2.0, con las mismas condiciones que el modelo base; no se imponen restricciones adicionales de uso comercial en la información disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo completo sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Ficheros GGUF: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Sitio del autor: https://openuncensored.com
