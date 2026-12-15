# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. No es un modelo de proposito general, sino un checkpoint experimental de investigacion entrenado para la tarea WebShop (compra online simulada), dentro de un estudio sobre modelos del mundo ("imagined experience") aplicados a agentes.

El entrenamiento se organiza en dos etapas secuenciales: primero una etapa de modelado del mundo (18.911 filas de transiciones estado-accion -> siguiente observacion, una epoca completa, 4.728 pasos) y despues una etapa de imitacion de experto (15.678 filas de `osunlp/early-experience`, detenida en el paso 3.000 de un calendario de 5.248 pasos, es decir, 0,77 epocas). Los pesos publicados son una instantanea intermedia de esa segunda etapa, no el modelo final.

Su relevancia es acotada: sirve como artefacto reproducible de un experimento concreto de investigacion sobre agentes y modelos del mundo, no como modelo para produccion ni para uso general. El autor reporta un resultado de 30,5 de exito y 52,5 de puntuacion en WebShop con 256 episodios de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (3,61 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16 en el repositorio) |
| Idiomas soportados | no disponible en los metadatos; el modelo base Llama 3.2 soporta oficialmente ingles y otros idiomas, pero la model card no lo detalla |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamano del repositorio: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,61 mil millones de parametros. El ajuste se realizo con LlamaFactory en modo SFT de ajuste completo, con tasa de aprendizaje 1e-5, calendario coseno con 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se ejecuto en el repositorio `github.com/patrickamadeus/imagined-experience` (rama `repro/srreal`, brazo `IWM`, ejecucion `NR_RUN=srrwsabreal`).

La etapa 1 (world model) entreno sobre 18.911 filas de transiciones (estado, accion) -> siguiente observacion, combinando transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct con el resultado que devolvio el entorno real; se completo una epoca (4.728 pasos de 4.728) con lote efectivo de 4 filas. La etapa 2 (imitation learning) partio de los pesos de la etapa 1 y entreno sobre 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`), con un calendario de 5.248 pasos del que solo se ejecutaron 3.000 (0,77 epocas). Los pesos publicados corresponden a esa instantanea intermedia; el estado del optimizador no se sube al repositorio, solo la configuracion, hashes del dataset y commit en `resume/`.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Modelado de transiciones de entorno: dado un estado y una accion, predecir la siguiente observacion (etapa world model).
- Ejecucion de la tarea WebShop: navegacion por un catalogo de productos y seleccion de articulos para cumplir un objetivo de compra.
- Razonamiento de multiples pasos dentro de un episodio de agente (hasta 15 pasos en la evaluacion reportada).
- Soporte de tool calling / function calling: no disponible de forma verificada en este checkpoint; el modelo base lo soporta, pero la model card no lo confirma tras el ajuste.
- Capacidades multilingues: no disponibles de forma verificada; el ajuste se hizo sobre datos en ingles de WebShop.
- Modo de razonamiento explicito ("thinking"): no disponible.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion en agentes basados en LLM sobre WebShop: el checkpoint sirve para reproducir o comparar el brazo `IWM` del experimento `imagined-experience`, cargandolo con los scripts del repositorio del autor.
- Estudio de modelado del mundo para agentes: permite evaluar si el preentrenamiento con transiciones (estado, accion) -> siguiente observacion mejora la imitacion posterior en un entorno de compra simulado.
- Analisis de checkpoints intermedios: al ser una instantanea en el paso 3.000 de 5.248, es util para estudiar la curva de aprendizaje y el efecto de detener el entrenamiento antes de completar el calendario.
- Reproduccion de resultados de investigacion: el repositorio incluye configuracion exacta, hashes del dataset y commit, lo que facilita replicar la evaluacion de 256 episodios con semillas 1000+.
- Generacion de datos sinteticos de transiciones para entornos simulados: la etapa world model puede emplearse para proponer observaciones alternativas ante acciones, siempre que se valide contra el entorno real.
- Base para ajustes posteriores especificos de tarea: al estar construido sobre Llama-3.2-3B-Instruct con licencia Llama 3.2, puede servir de punto de partida para otros SFT en tareas de agente, sujeto a los terminos de la licencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 30,5 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuacion | 52,5 | Misma configuracion anterior |

Los resultados corresponden a los pesos en el paso 3.000 de 5.248. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se recomienda al menos 12-16 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones a partir del tamano de parametros; el repositorio no publica versiones cuantizadas).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento y evaluacion a escala; para inferencia, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo publica safetensors, por lo que la cuantizacion debe generarse localmente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248`) | 3,61 mil millones | 4.096 en entrenamiento | Agente WebShop (world model + imitation) | llama3.2 | Hugging Face, 29 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,61 mil millones | 128.000 tokens (segun model card oficial) | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| `osunlp/early-experience` (modelos expertos de WebShop) | no disponible | no disponible | Agente WebShop experto | no disponible | Hugging Face |

La comparativa con otros checkpoints del mismo experimento (otros brazos y etapas del repositorio `imagined-experience`) no esta disponible en la informacion proporcionada. Frente al modelo base, este checkpoint sacrifica capacidades generales para especializarse en WebShop, y su evaluacion solo cubre esa tarea.

## Limitaciones y advertencias

- Es una instantanea intermedia (paso 3.000 de 5.248): el rendimiento puede ser inferior al del modelo al final del calendario de entrenamiento.
- Especializacion estrecha: el ajuste se hizo sobre datos de WebShop en ingles; el comportamiento fuera de esa tarea no esta caracterizado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinacion: el modelo base Llama 3.2 puede generar contenido incorrecto; en tareas de agente, las observaciones predichas por el componente world model pueden no corresponder al entorno real.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base y de los datos de WebShop.
- Idiomas: no verificados tras el ajuste; se espera un rendimiento degradado fuera del ingles.
- Restricciones de licencia: licencia Llama 3.2, que impone condiciones de uso (politica de uso aceptable, atribucion "Built with Llama" y requisitos para despliegue comercial a gran escala); revisar los terminos antes de cualquier uso en produccion.
- Uso en produccion: no recomendado; se trata de un artefacto de investigacion con 29 descargas, sin pruebas de robustez, seguridad ni latencia publicadas.
- El estado del optimizador no esta en el repositorio, por lo que reanudar el entrenamiento exactamente desde este checkpoint requiere reconstruirlo a partir de la configuracion en `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.3000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: `osunlp/early-experience` (webshop/expert_sft.jsonl)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
