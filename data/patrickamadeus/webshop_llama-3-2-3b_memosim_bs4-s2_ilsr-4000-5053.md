# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.4000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.4000.5053 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio extraido en el paso 4.000 de un entrenamiento programado para 5.053 pasos, dentro de una ejecucion experimental identificada como `srrwsmemoq_s2`, con brazo `MemoSim` y rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del repositorio sugiere un entrenamiento orientado a tareas de tipo WebShop (compra interactiva en entorno web simulado), aunque la model card no documenta explicitamente el dataset ni el objetivo.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros segun los pesos en safetensors, y se distribuye bajo licencia Llama 3.2. El repositorio ocupa 7,2 GB, lo que corresponde a los pesos en precision bf16/fp16 sin cuantizar. Es relevante unicamente como artefacto de investigacion reproducible: no es un modelo de proposito general, no tiene descargas ni likes, y la informacion publicada es minima (solo pesos y configuracion de reanudacion).

La publicacion no incluye pipeline declarado, idiomas soportados, resultados de evaluacion ni descripcion del dataset de entrenamiento. Cualquier uso en produccion requeriria validacion propia, ya que se desconoce el efecto real del ajuste sobre las capacidades originales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base soporta 128.000 tokens; el ajuste no lo documenta) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con 3.606.752.256 parametros. El ajuste fino se realizo sobre el checkpoint instruct oficial de Meta, segun el campo `base_model` de la model card.

El entrenamiento corresponde a una ejecucion de investigacion con brazo `MemoSim`, batch size 4 y semilla o configuracion `s2`, dentro de un schedule de 5.053 pasos del que se publica el checkpoint del paso 4.000. El autor indica que el estado del optimizador permanece en la maquina de entrenamiento y que el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o alguna innovacion tecnica adicional. El nombre del repositorio y del run apuntan a un escenario WebShop, pero esto no se confirma en la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener dialogos multi-turno (propia del modelo base).
- No se documenta soporte de tool calling ni function calling especifico tras el ajuste.
- No se documenta soporte de agentes ni de razonamiento multi-paso verificado.
- Capacidades multilingues no declaradas; dependen del modelo base.
- No se declara modo thinking, vision ni audio.
- El ajuste podria estar orientado a interacciones de compra en entornos web simulados (WebShop), pero no hay evidencia publicada de ello.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o comparar el entrenamiento `srrwsmemoq_s2` usando el directorio `resume/` con la configuracion y los hashes del dataset.
- Estudio de ajuste fino sobre Llama 3.2 3B: util para analizar como evoluciona el modelo en el paso 4.000 frente al checkpoint final de 5.053 pasos.
- Evaluacion de agentes en entornos WebShop: si el ajuste esta efectivamente orientado a ese dominio, serviria como punto de partida para tareas de navegacion y compra simuladas, aunque requeriria validacion propia.
- Baseline en ablaciones: comparar el brazo `MemoSim` con otras variantes del mismo repositorio de investigacion.
- Prototipado local de bajo coste: con 3,6 mil millones de parametros cabe en GPU de consumo y permite experimentar con cuantizacion propia.
- Analisis de deriva respecto al modelo base: medir con evaluaciones propias cuanto del comportamiento instruct original se conserva tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 10-12 GB como minimo.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4 GB de pesos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 2,2-2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para uso en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4/8 bits, y en 12 GB o mas en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers; el repo solo incluye safetensors, por lo que para llama.cpp u Ollama habria que convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.4000.5053 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128.000 tokens | MIT | Hugging Face |

El checkpoint aqui descrito no aporta mejoras documentadas frente al modelo base; su interes es exclusivamente experimental. Los datos de parametros de los modelos comparados son aproximados y no provienen de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- No hay evaluacion publicada: se desconoce si el ajuste degrada las capacidades instruct originales.
- El checkpoint es intermedio (paso 4.000 de 5.053); no es el modelo final del entrenamiento.
- La model card no describe el dataset, los idiomas ni el objetivo concreto, lo que impide evaluar sesgos.
- Riesgo de alucinacion inherente al modelo base, sin mitigaciones documentadas.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de cualquier despliegue.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad.
- El repositorio incluye el estado del optimizador solo en la maquina de entrenamiento, no aqui; la reproducibilidad depende del directorio `resume/`.
- No apto para produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.4000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de investigacion: https://github.com/patrickamadeus/imagined-experience
