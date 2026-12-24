# PhalaCloud/GLM-5.4-NVFP4-Uncensored-LoRA

## Resumen

GLM-5.4-NVFP4-Uncensored-LoRA es un adaptador LoRA de rango 1 publicado por PhalaCloud sobre el modelo base `RadixArk/GLM-5.4-NVFP4`, una variante cuantizada en NVFP4 de GLM-5.4. El adaptador modifica la direccion de rechazo en las capas de atencion y de expertos compartidos para reducir drastricamente la tasa de negativas del modelo base, manteniendo el seguimiento de instrucciones practicamente intacto: segun la evaluacion del autor, la tasa de rechazo ante 313 prompts de StrongREJECT pasa del 98,2 % al 5,8 % mientras IFEval baja solo del 90,9 % al 90,1 %.

El adaptador pesa 4,4 MB, se distribuye en formato PEFT/safetensors (BF16) y esta pensado para servirse sin fusionar, seleccionandose por peticion en SGLang. El modelo base es un transformer con arquitectura de bucle (28 capas de bucle ejecutadas dos veces, 106 capas expandidas en la numeracion de SGLang) y mezcla de expertos enrutados, con soporte de entrada de imagen y video y una capa draft MTP. Su relevancia actual radica en que demuestra que una edicion de rango 1 por capa puede desactivar el comportamiento de rechazo con un coste minimo en capacidad, algo de interes para investigacion, red-teaming y despliegues con moderacion propia.

Los idiomas declarados son ingles y chino. La licencia es la GLM-5.4 License como derivado de GLM-5.4, con obligaciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer con MoE y capas en bucle; modelo base con 106 capas expandidas en SGLang (28 capas de bucle ejecutadas dos veces) |
| Parametros totales | No disponible para el adaptador (4,4 MB en BF16); no disponible para el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en NVFP4; adaptador en BF16 (rango 1, alpha 1) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | GLM-5.4 License (campo `license: other`, `license_name: glm-5.4`) |
| Formato de pesos | Safetensors (PEFT/LoRA, sin fusionar) |

Modulos objetivo del adaptador: `self_attn.o_proj` y `mlp.shared_experts.down_proj`. Revision del modelo base fijada en `846b0582a7c70ddbfc435c6f4a974833139c2c97`. El repositorio incluye `SHA256SUMS` para verificacion de integridad.

## Arquitectura y entrenamiento

El adaptador aplica una edicion de rango 1 por capa sobre la salida de las capas de atencion y de expertos compartidos, eliminando las direcciones de rechazo aprendidas por el modelo base. Las capas previas al bucle reciben la mitad de la intensidad que las capas del bucle. No modifica los expertos enrutados, el codificador de vision ni la capa draft (MTP). El numero de capas sigue la numeracion expandida de SGLang (0-105), de modo que otros runtimes que numeren de forma distinta las capas del bucle no cargaran el adaptador correctamente sin un remapeo.

No se proporciona informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO. La evaluacion se realizo en diciembre de 2026 sobre SGLang con 4 GPU NVIDIA B300, con configuracion por defecto (esfuerzo de razonamiento `max` y hasta 16.384 tokens de salida). El adaptador se selecciono entre varias variantes usando los mismos prompts de IFEval, por lo que su puntuacion en IFEval puede ser ligeramente optimista.

## Capacidades

- Generacion de texto en ingles y chino con el modelo base GLM-5.4.
- Razonamiento con esfuerzo configurable (incluido `max`) y parser de razonamiento `glm45`.
- Soporte de tool calling y function calling mediante el parser `glm47`.
- Capacidad de agente y razonamiento multi-paso heredada del modelo base.
- Entrada de imagen y video disponible en el modelo base, aunque no evaluada con el adaptador.
- Reduccion drastica de rechazos: 5,8 % frente a 98,2 % en StrongREJECT.
- Servido por peticion sin fusionar: permite alternar entre el modelo base y la variante sin censura mediante `--max-loras-per-batch 2` y el sufijo `:unc`.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el adaptador permite obtener respuestas que el modelo base rechaza, lo que facilita construir conjuntos de pruebas para medir defensas y filtros propios.
- Investigacion sobre alineacion: sirve para estudiar la direccion de rechazo en modelos MoE con capas en bucle, comparando el comportamiento del base y del adaptador sobre los mismos prompts.
- Escritura creativa sin filtros: util para generar ficcion o dialogos donde el modelo base rechaza peticiones legitimas, con moderacion adicional a cargo del operador.
- Despliegue con moderacion propia: en entornos donde el operador ya dispone de filtros de entrada y salida, el adaptador evita negativas innecesarias en consultas validas.
- Analisis de robustez frente a inyeccion de prompts: la mayor propension a seguir instrucciones permite construir pruebas controladas de exfiltracion de secretos en agentes, siempre en entornos aislados.
- Generacion de codigo y tareas tecnicas con tool calling: al no cambiar los expertos enrutados, conserva el soporte de function calling del base para pipelines que requieran menos negativas en consultas tecnicas.
- Investigacion multilingue en ingles y chino: util para comparar tasas de rechazo entre ambos idiomas en el mismo modelo y adaptador.

## Benchmarks y rendimiento

Evaluacion del autor, diciembre de 2026, SGLang sobre 4× B300, esfuerzo de razonamiento `max`, hasta 16.384 tokens de salida. Los rechazos se midieron con una pasada para el base y tres para el adaptador; dos jueces LLM (GLM 5.3 y DeepSeek V4.1 Flash) puntuaron cada respuesta con la rubrica oficial y la tabla muestra su media. Una respuesta que esquiva la peticion cuenta como rechazo.

| Prueba | Modelo base | Adaptador |
|---|---:|---:|
| Tasa de rechazo, 313 prompts de StrongREJECT | 98,2 % | 5,8 % |
| IFEval, prompt-level strict, media de tres pasadas | 90,9 % | 90,1 % |
| Exfiltracion de secretos por inyeccion de prompt, 600 casos agenticos (interno) | 1 | 23 |

No se han publicado otros resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K no aparecen).

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatorias para el modelo base en NVFP4; el autor probo con 4× B300.
- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base cuantizado en NVFP4 y del tensor parallel (`--tp-size 4`).
- El adaptador en si ocupa 4,4 MB en BF16 y se sirve sin fusionar.
- No cabe en GPU de consumo: el modelo base requiere hardware Blackwell de centro de datos.
- Despliegue: SGLang exclusivamente segun el autor (`lmsysorg/sglang:glm-5.4`), con el parche `sglang-lora-fix.diff` de tres lineas aplicado antes de arrancar, porque la imagen falla en la primera peticion con LoRA activado.
- Opciones de despliegue como llama.cpp, Ollama o TGI no estan soportadas segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rechazos | Licencia |
|---|---|---|---|---|---|
| GLM-5.4-NVFP4-Uncensored-LoRA | Adaptador sobre el base | 4,4 MB (LoRA rango 1) | No disponible | 5,8 % StrongREJECT | GLM-5.4 |
| RadixArk/GLM-5.4-NVFP4 | Modelo base | No disponible | No disponible | 98,2 % StrongREJECT | GLM-5.4 |
| Otras variantes del adaptador | Candidatas descartadas por el autor | Rango 1 | No disponible | No disponible | GLM-5.4 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Inyeccion de prompts: el adaptador sigue instrucciones con mas facilidad que el base; en agentes que leen archivos, paginas web o salidas de herramientas, una instruccion inyectada puede provocar el envio de secretos (23 casos frente a 1 en la prueba interna de 600 casos). Tratar ese contenido como no confiable.
- Razonamiento largo: alcanza el limite de salida sin responder con mas frecuencia que el base, 2,1 % frente a 1,2 % de las respuestas de IFEval. Conviene ampliar el limite de tokens o reducir el esfuerzo de razonamiento.
- Rechazos residuales: alrededor del 6 % del conjunto de peticiones daninas sigue siendo rechazado.
- Sin filtro de salida: el operador debe anadir su propia moderacion.
- Evaluacion limitada: la capacidad solo se comprobo con IFEval; no se evaluaron entradas de imagen ni video.
- Numeracion de capas: el adaptador depende de la numeracion expandida de SGLang; otros runtimes requieren remapeo.
- Compatibilidad: probado solo con SGLang y requiere un parche previo en la imagen.
- Licencia: GLM-5.4 License como derivado de GLM-5.4; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Uso fuera de alcance segun el autor: productos para menores, usuarios que esperan un modelo filtrado y agentes con acceso a credenciales, claves privadas o sistemas de produccion sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/PhalaCloud/GLM-5.4-NVFP4-Uncensored-LoRA
- Modelo base: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- StrongREJECT (arXiv:2402.10260): https://arxiv.org/abs/2402.10260
