# tenzro/cellgemma-e4b-gguf

## Resumen

CellGemma E4B es un ajuste fino del modelo Gemma 4 E4B de Google orientado a la prediccion de perturbaciones en celulas individuales (single-cell perturbation prediction), una tarea central en biologia computacional que consiste en predecir como cambia el perfil de expresion genica de una celula ante una intervencion experimental. El modelo original lo desarrolla Google; esta ficha concreta corresponde a la conversion a formato GGUF realizada por el usuario tenzro, publicada bajo licencia Apache-2.0 y pensada para su uso con llama.cpp tanto en CPU como en GPU NVIDIA.

La relevancia de esta publicacion es practica: permite ejecutar un modelo especializado en biologia sobre infraestructura estandar de llama.cpp, sin necesidad de todo el stack de transformers. La conversion no es trivial y el autor documenta dos desviaciones tecnicas respecto a una conversion estandar: el tratamiento de los aproximadamente 20.000 simbolos de genes como tokens anadidos de tipo USER_DEFINED, y la conservacion en F32 de dieciseis tensores de las capas 0 a 4 para evitar que la cuantizacion Q8_0 produzca solo tokens de control.

El modelo cuenta con 7.730.531.626 parametros totales (segun safetensors del modelo base), un repositorio de 9,5 GB y un unico archivo GGUF de 9.467.496.256 bytes en cuantizacion Q8_0. Esta etiquetado como uso exclusivo de investigacion y no apto para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, ajuste fino para biologia single-cell); detalles de capas y atencion no disponibles |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (con 16 tensores en F32); el autor menciona builds previos en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es google/cellgemma-e4b, un ajuste fino de Gemma 4 E4B para prediccion de perturbaciones en celulas individuales. La model card de esta conversion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al modelo original de Google y no se reproducen aqui. Lo que si se documenta es la existencia de una segunda etapa, denominada ExpressionDecoder, que se mantiene sin cambios y se ejecuta mediante el script stage2_decode.py.

La innovacion tecnica destacable de esta publicacion esta en la conversion, no en el entrenamiento. Primero, los simbolos de genes se marcan como USER_DEFINED en el GGUF para que llama.cpp los trate como cadenas completas y no los fragmente con BPE, igualando el comportamiento del tokenizer de Hugging Face; el autor verifica que los ids de prompt coinciden exactamente con transformers en los dos ejemplos de la model card (4128 y 4484 tokens). Segundo, una cuantizacion Q8_0 plana generaba unicamente tokens de control en CPU con llama.cpp b9073; el bisecado identifico los tensores FFN de las capas 0 a 4 como causa, y se almacenan dieciseis tensores en F32 (una build anterior en F16 desbordaba en el backend CUDA y devolvia solo tokens de control). La plantilla de chat esta embebida y reproduce el wrapper exacto de la model card sin bloque de razonamiento.

## Capacidades

- Prediccion de perturbaciones en celulas individuales: genera conjuntos de genes diferencialmente expresados ante una intervencion.
- Modelado de expresion genica con vocabulario de aproximadamente 20.000 simbolos de genes tratados como tokens atomicos.
- Generacion de texto conversacional segun la plantilla de chat embebida (etiqueta conversational en los tags).
- Ejecucion en CPU y en GPU NVIDIA mediante llama.cpp, con backend CUDA.
- Compatibilidad con endpoints tipo OpenAI (/v1/chat/completions), segun el tag endpoints_compatible.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito; la plantilla renderiza sin bloque de pensamiento.

## Casos de uso

- Analisis de perturbaciones geneticas in silico: dado un gen o compuesto de intervencion, el modelo predice el perfil de genes diferencialmente expresados, lo que permite priorizar experimentos de laboratorio antes de ejecutarlos.
- Validacion de hipotesis en transcriptomica: comparar la prediccion del modelo con datos reales de scRNA-seq para descartar o reforzar hipotesis mecanisticas.
- Reproduccion de referencia en pipelines bioinformaticos: al coincidir los ids de prompt con transformers, sirve para integrar el modelo en flujos existentes basados en Hugging Face sin reescribir el preprocesado.
- Despliegue en infraestructura sin GPU de gama alta: la version Q8_0 corre en CPU, lo que facilita su uso en servidores de laboratorio o estaciones de trabajo sin aceleradores dedicados.
- Prototipado rapido con llama.cpp y Ollama-compatibles: util para investigadores que quieren iterar sobre prompts y ejemplos de la model card sin montar el stack completo de transformers.
- Docencia y experimentacion metodologica: permite estudiar el efecto de la cuantizacion en modelos especializados y comparar salidas frente a la referencia en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una verificacion de equivalencia frente a la referencia de transformers de Google con decodificacion greedy y 256 tokens nuevos:

| Ejemplo | Ids de prompt iguales | Mismo token en posicion (de 256) | Prefijo comun | Solapamiento top-50 genes |
|---|---|---|---|---|
| tahoe | si (4128) | 172 | 15 | 50/50 |
| k562 | si (4484) | 164 | 65 | 45/50 |

Las diferencias se describen como intercambios de orden entre genes vecinos y deriva normal de cuantizacion; el autor afirma que los conjuntos de genes coinciden.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 9,47 GB, por lo que la inferencia en GPU requiere al menos unos 10-11 GB de VRAM considerando overhead de contexto y buffers.
- GPU recomendadas: cualquier GPU NVIDIA con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). El autor advierte que el backend CUDA es sensible a la precision de los tensores problematicos y que F16 desbordaba.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en tarjetas de 8 GB no cabe en Q8_0.
- Despliegue: llama.cpp (version de referencia b9073 en las pruebas), con soporte de servidor compatible con /v1/chat/completions. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tenzro/cellgemma-e4b-gguf | 7,73 B | no disponible | GGUF Q8_0 | Apache-2.0 | Conversion comunitaria para llama.cpp |
| google/cellgemma-e4b | 7,73 B | no disponible | safetensors | Apache-2.0 | Modelo base de referencia; requiere transformers y la etapa ExpressionDecoder |
| Gemma 4 E4B (generalista) | no disponible | no disponible | safetensors/GGUF | licencia de Gemma | No especializado en single-cell; no directamente comparable en la tarea |

No se dispone de datos de rendimiento comparado con otros modelos de prediccion de perturbaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo de investigacion: el autor indica explicitamente que no debe emplearse para decisiones clinicas.
- La cuantizacion Q8_0 plana falla en este modelo (genera solo tokens de control); es necesario usar exactamente este archivo con los tensores F32, no una conversion propia sin las correcciones descritas.
- El backend CUDA es fragil ante cambios de precision: builds en F16 devolvieron solo tokens de control.
- El tokenizer modificado (USER_DEFINED para simbolos de genes) es imprescindible para que los ids de prompt coincidan con la referencia; usar otro tokenizer altera la entrada del modelo.
- Riesgo de alucinacion en la generacion de conjuntos de genes: el autor solo verifica solapamiento top-50, no validez biologica global.
- No se documentan sesgos, cobertura de idiomas ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero la restriccion de uso investigacion y la naturaleza del dominio desaconsejan aplicaciones clinicas.
- Diferencias de orden entre genes vecinos respecto a la referencia, atribuidas a deriva de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tenzro/cellgemma-e4b-gguf
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Script de la etapa 2 (ExpressionDecoder): stage2_decode.py, referenciado en la model card del repositorio (sin URL directa en la informacion disponible).
