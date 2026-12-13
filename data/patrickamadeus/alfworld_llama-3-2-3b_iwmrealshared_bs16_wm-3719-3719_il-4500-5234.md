# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4500.5234

## Resumen

Este repositorio contiene un checkpoint de ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de los pesos correspondientes al paso 4.500 de un entrenamiento programado para 5.234 pasos, dentro de una ejecución experimental denominada srralfabreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento sobre el entorno ALFWorld con alguna variante de aprendizaje por imitacion y modelado de mundo (IWM, WM, IL en la nomenclatura del autor).

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros en su version Instruct, por lo que hereda el transformer decoder-only denso con RoPE, GQA y ventana de contexto de 128.000 tokens del modelo original de Meta. El checkpoint tiene 3.606.752.256 parametros en safetensors y ocupa 7,2 GB en el repositorio, lo que corresponde a pesos en precision de 16 bits.

La relevancia de este artefacto es acotada: no es un modelo de proposito general publicado con documentacion de capacidades, sino un checkpoint intermedio de investigacion sobre agentes en entornos textuales. No hay model card con resultados, benchmarks ni instrucciones de uso mas alla de la procedencia del entrenamiento, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), derivado de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en 16 bits) |
| Idiomas soportados | no disponible (se heredan los del modelo base, sin confirmacion del autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA), codificacion posicional rotatoria (RoPE) y normalizacion RMSNorm pre-normativa. El modelo base fue entrenado por Meta con destilacion de logits desde modelos mayores y un proceso de alineacion con RLHF y DPO; este checkpoint hereda esa inicializacion y aplica encima un entrenamiento adicional.

Segun la model card, el ajuste se realizo durante 5.234 pasos con tamano de lote 16, y este repositorio contiene los pesos del paso 4.500. El nombre codifica la configuracion experimental: ALFWorld como entorno, variante IWM (probablemente aprendizaje por imitacion con modelado de mundo), y las cifras 3719.3719 y 4500.5234 como rangos de pasos de las fases de modelado de mundo y de aprendizaje por imitacion. El directorio resume/ del repositorio conserva la configuracion exacta, los hashes del dataset y el commit de git. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en esta fase.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y generacion de codigo, limitados por el tamano de 3.000 millones de parametros del modelo de partida.
- Entrenamiento orientado a tareas de agente en entornos textuales (ALFWorld), con posible soporte de planificacion multi-paso segun la nomenclatura del autor.
- Soporte de tool calling y function calling: no confirmado en este checkpoint; el modelo base no lo documenta de forma nativa.
- Capacidades multilingues: no disponibles de forma especifica; se heredan las del modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes sobre entornos textuales: el checkpoint sirve para reproducir o continuar los experimentos de la rama repro/srreal, cargando los pesos en el paso 4.500 y reanudando el entrenamiento con el estado del optimizador conservado en la maquina original.
- Evaluacion de politicas de imitacion en ALFWorld: permite medir la tasa de exito en tareas de manipulacion de objetos y navegacion de habitaciones descritas en texto, comparando con el modelo base sin ajustar.
- Ablaciones de modelado de mundo: al estar etiquetado como variante IWM con fases WM e IL, se puede usar para analizar como afecta el preentrenamiento con modelado de mundo al aprendizaje por imitacion posterior.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones etiquetadas para ampliar datasets de entrenamiento de agentes, siempre que se valide la calidad de las trayectorias.
- Prototipado de asistentes de instrucciones en un solo GPU: con 3.600 millones de parametros en 16 bits (unos 7 GB), cabe en GPUs de consumo como la RTX 4090 y permite iterar rapido en tareas de instrucciones generales.
- Estudio de degradacion por ajuste fino: comparar este checkpoint con el modelo base en tareas de lenguaje general permite cuantificar el olvido catastrofico provocado por el entrenamiento especifico en ALFWorld.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en 16 bits: aproximadamente 7,2 GB solo para pesos, mas memoria para el KV cache; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (cuantizacion no publicada por el autor, pero aplicable con herramientas estandar sobre el modelo base).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en 16 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en 16 bits y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque la conversion a GGUF requiere realizarla manualmente a partir de los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWM...) | 3.606 M | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 | MIT | Hugging Face |

La comparacion con alternativas de la misma categoria es desfavorable en cuanto a documentacion y validacion: el checkpoint no publica evaluaciones, mientras que los modelos base y las alternativas de Qwen y Microsoft cuentan con benchmarks publicados y comunidades activas. La ventaja diferencial de este repositorio es exclusivamente su valor como artefacto de investigacion sobre agentes en ALFWorld.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.500 de 5.234, por lo que no representa el resultado final del entrenamiento.
- Sin evaluacion publicada: no hay benchmarks, curvas de aprendizaje ni comparaciones con el modelo base.
- Sin model card funcional: no se documentan capacidades, idiomas, limitaciones ni instrucciones de uso.
- Riesgo de olvido catastrofico: el ajuste fino sobre ALFWorld puede degradar el rendimiento en tareas generales de lenguaje respecto al Llama 3.2 3B Instruct original.
- Riesgo de alucinacion: inherente al modelo base, sin mitigaciones adicionales documentadas.
- Licencia Llama 3.2: el uso comercial esta sujeto a los terminos de la Llama 3.2 Community License, incluida la clausula de denominacion y las restricciones de uso aceptable de Meta.
- Idiomas: no confirmados; el ajuste en un entorno en ingles puede reducir el rendimiento multilingue respecto al modelo base.
- Reproducibilidad: la reanudacion exacta del entrenamiento requiere el estado del optimizador, que no esta en el repositorio, y los hashes del dataset referenciados en resume/.
- Cero adopcion: sin descargas ni validacion por parte de la comunidad, no se recomienda su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
