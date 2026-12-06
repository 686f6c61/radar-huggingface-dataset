# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5062.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5062.5062 es un ajuste fino (fine-tune) completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No es un modelo de proposito general ni un lanzamiento de producto: es el checkpoint final (paso 5.062 de un schedule de 5.062 pasos) de un experimento de investigacion sobre agentes, aparentemente orientado al entorno WebShop (compra simulada en web). El nombre codifica el setup del experimento: arm MemoSimInv, batch size 4 y run ILSR.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.212.749.824 parametros reales segun los pesos safetensors. El repositorio pesa 12,9 GB, lo que corresponde a pesos en precision completa (bf16/fp16) mas el directorio `resume/` con la configuracion de entrenamiento, hashes del dataset y el commit de git. No se publican tarjetas con metricas, idiomas ni benchmarks; la model card es minima y solo documenta el origen del entrenamiento.

Su relevancia es acotada y de nicho: sirve como artefacto reproducible de un estudio sobre memoria, similitud e inversion en politicas de agentes LLM dentro de WebShop. Para uso en produccion no aporta ventajas frente al modelo base, y su interes principal es para investigadores que quieran replicar o auditar el experimento del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma en este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Llama 3.2 3B Instruct, un transformer decoder-only con atencion causal, RoPE y las optimizaciones habituales de la familia Llama 3.2 (GQA en el modelo base). No hay innovaciones arquitectonicas propias: el checkpoint conserva la topologia del modelo base y solo cambian los pesos.

El entrenamiento consistio en un schedule de 5.062 pasos con batch size 4, ejecutado en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience, bajo el run `srrwsmemoqinv` y el brazo experimental `MemoSimInv`. El nombre sugiere un estudio sobre memoria (Memo), similitud (Sim) e inversion (Inv) aplicado a politicas de agente en WebShop. No se especifican el numero de tokens vistos, la composicion del dataset, ni si hubo RLHF, DPO o preference tuning; el repositorio incluye hashes de dataset en `resume/`, pero no se detallan en la informacion disponible. Tampoco se documenta el optimizador ni la tasa de aprendizaje.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato chat (el modelo base es Instruct).
- Capacidad de actuacion como agente en entornos tipo WebShop: seleccion de acciones de compra, navegacion por catalogo y busqueda simulada, segun el proposito del experimento.
- Soporte de tool calling y function calling: no confirmado en este fine-tune; el modelo base lo soporta parcialmente, pero no hay evidencia de que el ajuste lo preserve.
- Razonamiento multi-paso y agentes: el entrenamiento esta orientado a interacciones multi-turno en un entorno de agente, pero no se publican evaluaciones.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint y comparar la politica aprendida con el modelo base en WebShop, usando el directorio `resume/` para verificar configuracion, hashes y commit.
- Auditoria de metodologia: analizar como un fine-tune de 5.062 pasos con batch size 4 modifica el comportamiento de un Llama 3.2 3B en tareas de decision secuencial.
- Baseline para estudios de memoria y similitud en agentes: servir como punto de comparacion frente a otros brazos del mismo repositorio (MemoSimInv frente a variantes sin memoria o sin inversion).
- Prototipado de agentes de compra simulada: usar el modelo como policy en entornos de e-commerce sinteticos para generar trayectorias de navegacion y evaluar recompensas.
- Docencia y formacion: ejemplo practico de fine-tune completo sobre Llama 3.2 3B con trazabilidad de configuracion y dataset.
- Investigacion sobre olvido catastrofico: comparar el rendimiento del checkpoint en tareas generales frente al modelo base para medir la degradacion tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-12 GB segun longitud de contexto.
- VRAM estimada en cuantizacion 8 bits: unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB (requiere convertir los pesos safetensors, ya que no se publican GGUF).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con `AutoModelForCausalLM` para uso directo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5062.5062 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigacion sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128k tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicas |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32k tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128k tokens | MIT | Hugging Face | Alternativa con licencia MIT |

La comparativa se limita a parametros y licencia: no hay datos de rendimiento de este checkpoint que permitan comparar calidad. Frente al modelo base, la unica diferencia documentada es el ajuste en WebShop, sin evidencia publica de mejora o degradacion.

## Limitaciones y advertencias

- No se publican evaluaciones: se desconoce si el fine-tune mejora o degrada las capacidades del modelo base en tareas generales.
- Riesgo de olvido catastrofico: un ajuste de 5.062 pasos sobre un dataset especifico de WebShop puede degradar el rendimiento en tareas fuera de dominio.
- Sesgos: no documentados; hereda los sesgos de Llama 3.2 3B Instruct y los del dataset de entrenamiento, que no se detalla.
- Alucinacion: sin datos especificos; el modelo base presenta alucinaciones y el ajuste no incluye salvaguardas adicionales.
- Limitaciones de contexto e idioma: no confirmadas en este checkpoint; el modelo base soporta 128k tokens y multiples idiomas, pero el fine-tune puede haber reducido el rendimiento multilingue.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial (umbral de 700 millones de usuarios mensuales) y obligacion de incluir el aviso "Built with Llama".
- Repositorio de investigacion con 0 descargas y 0 likes: no hay soporte, mantenimiento ni garantia de reproducibilidad fuera del entorno del autor.
- El directorio `resume/` contiene configuracion y hashes, pero no el estado del optimizador; reanudar el entrenamiento exacto no es posible solo con este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5062.5062
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper de WebShop: no disponible en la informacion proporcionada
- Demo: no disponible
