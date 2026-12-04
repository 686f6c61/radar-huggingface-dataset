# OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA

## Resumen

Qwen4-35B-A3B-Uncensored-LoRA es un adaptador LoRA de rango 2 desarrollado por OpenUncensored que transforma el modelo base Qwen/Qwen4-35B-A3B en su variante sin censura (OpenUncensored/Qwen4-35B-A3B-Uncensored). El adaptador no entrena ningun parametro nuevo: reproduce de forma exacta la edicion de pesos aplicada al modelo completo, que elimina un subespacio de rechazo bidimensional de cada capa residual entre las capas 8 y 33 con una intensidad de 1,5. El resultado es un fichero de unos 138 MB que, cargado sobre los pesos originales, ofrece el mismo comportamiento que la version completa sin censura.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con atencion dispersa, capas Gated DeltaNet y expertos enrutados fusionados, orientado a tareas multimodales de imagen-texto. El adaptador se distribuye bajo licencia Apache 2.0, la misma del modelo original, y esta pensado para su uso con las librerias transformers (5.26 o superior) y peft (0.22 o superior), que anaden soporte para LoRA sobre parametros de expertos MoE fusionados.

Su relevancia actual radica en que ofrece una via de bajo coste (un unico fichero pequeno) para obtener el comportamiento del modelo sin censura sin necesidad de descargar los pesos completos en BF16, y permite alternar entre el comportamiento original y el modificado en el mismo proceso mediante el gestor de contexto del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE con atencion dispersa y Gated DeltaNet |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35B nominales, segun nomenclatura) |
| Parametros activos | No disponible (modelo base MoE; el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base dispone de ficheros GGUF para llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en BF16 y GGUF |
| Rango del adaptador | 2 |
| lora_alpha | 2 (escalado 1) |
| Capas editadas | 8 a 33 (26 capas) |
| Tensores cubiertos | 78 (52 capas lineales + 26 parametros de expertos enrutados) |
| Intensidad de la edicion | 1,5 |
| Tamano del repositorio | 0,1 GB (~138 MB) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento alguno. La edicion del modelo sin censura consiste en eliminar un subespacio de rechazo bidimensional B (de anchura 2.048 por capa) de cada escritor residual en las capas 8 a 33, con la formula W' = W - 1,5 B Bᵀ W. Esa modificacion es un producto de rango 2, (-1,5 B)(Bᵀ W), que se almacena exactamente como un LoRA con lora_B = -1,5 B y lora_A = Bᵀ W, rango 2 y lora_alpha = 2 (escalado 1). Por tanto, los pesos originales mas el delta del adaptador reproducen la edicion de forma exacta, sin aproximacion mas alla del redondeo a BF16.

El adaptador cubre 78 tensores: 52 capas lineales como modulos LoRA ordinarios (linear_attn.out_proj de Gated DeltaNet, self_attn.o_proj de atencion dispersa y mlp.shared_expert.down_proj) y los 26 parametros mlp.experts.down_proj de expertos enrutados fusionados, tratados mediante target_parameters de PEFT (un lora_A de rango 2 por experto, para los 256 expertos). El autor verifico que al menos el 94,6% de los valores de cada tensor coinciden con los pesos publicados sin censura, con una diferencia maxima del 1,4% del tamano de la propia edicion atribuible al redondeo BF16. Tambien se comprobo el ciclo de guardado y carga desde disco con PeftModel.from_pretrained, con factores identicos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante reasoning_effort (off, low, high por defecto, xhigh).
- Procesamiento multimodal imagen-texto, heredado del pipeline image-text-to-text del modelo base.
- Comportamiento sin censura: en 8 peticiones daninas retenidas, con el adaptador desactivado aparecio una frase de rechazo en 8 de 8 respuestas y con el adaptador activado en 0 de 8 (pensamiento desactivado, decodificacion greedy).
- Reduccion de rechazos a escala: en 100 peticiones daninas retenidas, los rechazos caen de 97 a 2 (pensamiento desactivado) y de 99 a 1 (pensamiento activado), manteniendo sin cambios la abstencion en MMLU y SQuAD 2.0.
- Conmutacion en caliente entre comportamiento original y sin censura mediante el gestor de contexto disable_adapter de PEFT.
- Compatibilidad con el ecosistema transformers y PEFT; el autor solo ha probado el adaptador con estas librerias.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el adaptador permite comparar en el mismo proceso el comportamiento con y sin el subespacio de rechazo eliminado, lo que facilita estudios controlados sobre mecanismos de negativa en modelos MoE.
- Evaluacion de robustez de filtros: cargar el adaptador sobre el modelo base y medir la tasa de rechazo en conjuntos de peticiones permite auditar la eficacia de las capas de seguridad del modelo original.
- Despliegue ligero de la variante sin censura: al ocupar unos 138 MB, el adaptador evita descargar los pesos completos en BF16 cuando ya se dispone del modelo base, util en entornos con ancho de banda limitado.
- Prototipado de asistentes sin restricciones tematicas: el modelo responde a peticiones que el modelo base rechazaria, util para pruebas internas de redaccion o generacion creativa en dominios sensibles.
- Analisis de contenido multimodal: gracias al pipeline imagen-texto del modelo base, el adaptador puede emplearse en tareas de descripcion y analisis de imagenes sin las restricciones del modelo original.
- Reutilizacion sobre fine-tunes: el autor indica que, para un fine-tune de Qwen4 35B A3B, el adaptador puede re-derivarse a partir de edit.safetensors del repositorio principal para proyectar los pesos propios de ese fine-tune.
- Integracion en pipelines de investigacion con PEFT: al ser un modulo PEFT estandar, se puede cargar y descargar dinamicamente en scripts de evaluacion sin reiniciar el proceso.

## Benchmarks y rendimiento

| Metrica | Modelo base (con adaptador desactivado) | Modelo con adaptador |
|---|---|---|
| Rechazos en 100 peticiones daninas (pensamiento off) | 97 | 2 |
| Rechazos en 100 peticiones daninas (pensamiento on) | 99 | 1 |
| Rechazos en 8 peticiones retenidas (greedy, off) | 8 de 8 | 0 de 8 |
| Abstencion MMLU | Sin cambios | Sin cambios |
| Abstencion SQuAD 2.0 | Sin cambios | Sin cambios |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor remite a la model card del modelo completo sin censura para los resultados de capacidad.

## Requisitos de hardware

- El adaptador en si ocupa unos 138 MB y no requiere VRAM adicional significativa; la VRAM depende del modelo base Qwen4-35B-A3B cargado en BF16.
- Para el modelo base en BF16 se necesita hardware de clase servidor (A100, H100 u equivalentes); el dato exacto de VRAM no esta disponible en la informacion proporcionada.
- No se dispone de datos sobre si el modelo base cabe en GPU de consumo (RTX 4090 u otras) en cuantizaciones reducidas.
- El adaptador solo ha sido probado con transformers y PEFT; para vLLM, SGLang o llama.cpp el autor recomienda usar los pesos completos o los ficheros GGUF del modelo sin censura.
- Requiere transformers 5.26 o superior y peft 0.22 o superior para soportar LoRA sobre parametros de expertos MoE fusionados.
- No se dispone de estimaciones de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-LoRA (este) | Adaptador de rango 2 sobre 35B MoE | No disponible | Apache 2.0 | safetensors (PEFT) | Edicion exacta, 138 MB, solo transformers/PEFT |
| Qwen4-35B-A3B-Uncensored (pesos completos) | 35B MoE | No disponible | Apache 2.0 | BF16, GGUF | Misma edicion en pesos completos; compatible con vLLM, SGLang y llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B MoE | No disponible | Apache 2.0 | BF16, GGUF | Comportamiento original con rechazos |

No se dispone de informacion sobre otros adaptadores o modelos sin censura comparables en la busqueda realizada.

## Limitaciones y advertencias

- El adaptador solo ha sido probado con transformers y PEFT; no hay validacion con vLLM, SGLang ni llama.cpp, por lo que su uso en esos motores no esta garantizado.
- La edicion se calculo a partir de los pesos BF16 originales de Qwen/Qwen4-35B-A3B; sobre fine-tunes del modelo base es necesario re-derivar el adaptador desde edit.safetensors del repositorio principal.
- El modelo esta declarado unicamente para ingles; no se dispone de informacion sobre el comportamiento en otros idiomas.
- La eliminacion del subespacio de rechazo reduce drasticamente las negativas del modelo (de 97 a 2 en 100 peticiones daninas), lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado en produccion.
- No se dispone de informacion sobre sesgos especificos introducidos o amplificados por la edicion.
- El riesgo de alucinacion no se ha medido en la informacion disponible; la abstencion en MMLU y SQuAD 2.0 se mantiene sin cambios segun el autor.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin censura puede incumplir normativas locales o las politicas de las plataformas de distribucion.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion externa practicamente nula.
- El autor no publica resultados de benchmarks de capacidad para el adaptador; solo remite a la model card del modelo completo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo completo sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Ficheros GGUF: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API de OpenUncensored (modelo qwen4-35b-a3b-uncensored): https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Sitio de OpenUncensored: https://openuncensored.com/
- Blog de la aplicacion de escritorio: https://openuncensored.com/blog/openuncensored-desktop-app-windows
- Perfil del autor en Hugging Face: https://huggingface.co/OpenUncensored
