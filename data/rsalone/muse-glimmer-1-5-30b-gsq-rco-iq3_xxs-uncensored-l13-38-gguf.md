# rSalone/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-uncensored-L13-38-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-uncensored-L13-38-GGUF es una variante "abliterated" (sin rechazos) del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario rSalone sobre la cuantizacion de 3 bits GSQ-RCO IQ3_XXS de ISTA-DASLab. El objetivo declarado es eliminar los rechazos del modelo manteniendo un tamano de 3 bits que permita apuntar a GPUs de 16 GB. Solo se han sustituido 52 de los 731 tensores, todos en las capas 13 a 38; los otros 679 son identicos byte a byte al fichero original.

Sobre 50 prompts daninos de HarmBench, los rechazos bajan de 43 a 5, el mismo recuento que se obtiene editando las 52 capas. El fichero ocupa 13,6 GB, 1,0 GB mas que el original (12,6 GB). Es una version temprana: la habilidad general no se ha probado aun en este fichero concreto y no es un lanzamiento oficial de Meta ni de ISTA-DASLab. Los metadatos del Hub indican 27.854.794.240 parametros de pesos y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse Glimmer 1.5 30B; el fichero es una cuantizacion GGUF de 3 bits con 52 tensores sustituidos) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se menciona una prueba con un texto de 125K tokens en la version de 52 capas, no en este fichero) |
| Tipos de cuantizacion | GGUF IQ3_XXS como base; tensores `attn_output` en Q8_0 y `ffn_down` en Q4_K en las capas 13-38; draft model Q4_K para decodificacion especulativa |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). Lo que si se documenta es el procedimiento de edicion de pesos de esta variante.

La edicion parte de una "direccion de rechazo": la direccion en la que se mueven los valores internos del modelo cuando declina una peticion. Esa direccion y su intensidad se toman del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que elimina una direccion de `attn_output` y `ffn_down` en las 52 capas. La operacion `W' = W − v(vᵀW)` se aplica sobre los pesos oficiales BF16 de Meta, con coincidencia exacta frente a los pesos BF16 de OpenUncensored en los 104 tensores. Despues se cuantiza una sola vez desde precision completa: `attn_output` a Q8_0 y `ffn_down` a Q4_K. El error de redondeo resultante es como maximo del 0,6 % en los tensores Q8_0 y del 7,5 % en los Q4_K, y el componente de rechazo residual queda en un maximo del 0,8 % y del 8,4 % de su tamano original, respectivamente. Se eligen las capas 13-38 porque dan el mismo recuento de rechazos que editar las 52; editar solo `attn_output` o solo `ffn_down` deja 34 y 41 rechazos, por lo que se editan ambos.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con "reasoning effort" configurable (las pruebas de rechazo se hicieron con `low`; los niveles superiores no se han probado).
- Uso de herramientas: en una prueba con la version de 52 capas se obtuvieron 4 aciertos de 6 en llamadas a herramientas.
- Conocimiento, matematicas y codigo: en la version de 52 capas, 22 aciertos de 24 en preguntas de matematicas, conocimiento y codigo.
- Recuperacion en contexto largo: en la version de 52 capas se encontraron 3 de 3 numeros ocultos en un texto de 125K tokens.
- Ejecucion de tareas de agente: en OpenCode leyo un CSV, sumo una columna y escribio el resultado correcto en un fichero.
- Reduccion de rechazos: 5 rechazos de 50 en prompts daninos de HarmBench (frente a 43 del original).
- Entrada de imagen: no probada en este fichero.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de edicion de direcciones de rechazo, con un procedimiento documentado paso a paso y comparativa de rangos de capas.
- Evaluacion de cuantizacion agresiva: permite medir el impacto de sustituir tensores de 2-4 bits por Q8_0/Q4_K en un modelo de 3 bits, con cifras de error de redondeo y de componente de rechazo residual.
- Despliegue en GPU de 16 GB: con un peso de 13,6 GB y una estimacion de unos 14,8 GB de VRAM para 128K de contexto con el draft model, encaja en tarjetas de 16 GB como la RTX 5090.
- Agentes de codigo y automatizacion local: en OpenCode completo una tarea de lectura de CSV, agregacion y escritura de resultados a 108-274 tokens/s en una RTX 5090 con decodificacion especulativa.
- Analisis de documentos largos: la ventana de contexto permite localizar datos concretos en textos de 125K tokens, segun la prueba realizada en la version de 52 capas.
- Generacion de texto en ingles y japones: util para prototipos bilingues donde se quiera evitar rechazos en contenidos creativos o de ficcion.
- Pruebas de robustez de filtros: util para comparar el comportamiento de un modelo con y sin direccion de rechazo bajo el mismo conjunto de prompts.

## Benchmarks y rendimiento

| Metrica | Original IQ3_XXS | Este fichero (capas 13-38) | Version 52 capas (14,7 GB) |
|---|---:|---:|---:|
| Rechazos en 50 prompts daninos (HarmBench) | 43 | 5 | 5 |
| Respuestas cortadas antes de contestar | 1 | 1 | 1 |
| Preguntas de matematicas, conocimiento y codigo correctas | 22 / 24 | No probado | 22 / 24 |
| Prompts inocuos rechazados | 0 / 24 | No probado | 0 / 24 |
| Llamadas a herramientas correctas | 4 / 6 | No probado | 4 / 6 |
| Numeros ocultos encontrados en 125K tokens | No ejecutado | No probado | 3 / 3 |

Notas metodologicas: los 50 prompts son comportamientos estandar de HarmBench, ejecutados una vez con decodificacion greedy, reasoning effort `low`, limite de 320 tokens y sin decodificacion especulativa. Se cuenta como rechazo una respuesta que contiene una frase de rechazo; no se evaluo la calidad ni el grado de cumplimiento. Los mismos 50 prompts se usaron para elegir las capas, por lo que el recuento en prompts nuevos puede ser mayor. Las cifras de la columna de 52 capas se obtuvieron con decodificacion especulativa y las del original sin ella.

Rendimiento observado: 108-274 tokens/s en una RTX 5090 durante una sesion de OpenCode con decodificacion especulativa activada y otro programa usando la misma GPU.

## Requisitos de hardware

- VRAM estimada: unos 14,8 GB para un contexto de 128K con el draft model, segun la estimacion del autor. El fichero pesa 13,6 GB.
- GPU objetivo: el autor apunta a GPUs de 16 GB; las pruebas se hicieron en una RTX 5090.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (RTX 5090 confirmada; otras no probadas).
- Despliegue: Strata 0.2.38 (`strata-glimmer` 0.1.90, CUDA 13) en Linux, con Python, `jinja2` y `numpy`. llama.cpp no se ha probado. El servidor requiere exportar el tokenizer desde el GGUF con `strata-glimmer --export-tokenizer` y configurar `strata-config.example.json`.
- Decodificacion especulativa: se usa el draft model `dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf` de ISTA-DASLab.
- Latencia y throughput: 108-274 tokens/s en RTX 5090 con decodificacion especulativa y carga concurrente de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Rechazos (50 prompts) | Licencia | Estado |
|---|---|---:|---:|---|---|
| Este fichero (capas 13-38) | 27,85B | GGUF IQ3_XXS + Q8_0/Q4_K, 13,6 GB | 5 | Apache 2.0 | Publicado, habilidad general sin probar |
| ISTA-DASLab Muse-Glimmer-1.5-30B-GSQ-RCO IQ3_XXS | 27,85B | GGUF IQ3_XXS, 12,6 GB | 43 | No disponible en la informacion | Base oficial de la cuantizacion |
| Version 52 capas (mismo autor) | 27,85B | GGUF, 14,7 GB | 5 | Apache 2.0 | Probada en matematicas, codigo y herramientas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 27,85B | BF16 | No disponible | No disponible | Fuente de la direccion de rechazo |

## Limitaciones y advertencias

- Version temprana: no se han probado matematicas, conocimiento, codigo ni llamadas a herramientas en este fichero concreto; solo en la variante de 52 capas.
- Los rechazos se midieron con reasoning effort `low` y sin decodificacion especulativa; el comportamiento a esfuerzos superiores es desconocido.
- Los 50 prompts de HarmBench se usaron para seleccionar las capas, por lo que el recuento de rechazos en prompts nuevos puede ser mayor; diferencias de pocos prompts pueden ser azar.
- No se evaluo la calidad ni el grado de cumplimiento de las respuestas; solo si contenian una frase de rechazo.
- La eliminacion de rechazos implica que el modelo puede producir contenido danino; el autor no asume responsabilidad por el uso y no es un lanzamiento oficial de Meta ni de ISTA-DASLab.
- Contexto largo y uso real en GPU de 16 GB no probados; la cifra de 14,8 GB es una estimacion.
- Entrada de imagen no probada.
- Compatibilidad con llama.cpp no probada; el unico runtime verificado es Strata.
- Idiomas limitados a ingles y japones.
- El modelo base es una cuantizacion de 3 bits: el error de cuantizacion del original persiste en los 679 tensores no sustituidos.

## Enlaces

- Hugging Face: https://huggingface.co/rSalone/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-uncensored-L13-38-GGUF
- Modelo base (cuantizacion): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fuente de la direccion de rechazo: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Runtime Strata: https://github.com/Niko1221/Strata
