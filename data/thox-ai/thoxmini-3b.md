# Thox-ai/ThoxMini-3B

## Resumen

ThoxMini-3B (publicado en el repositorio como ThoxLlama-3B) es un adaptador LoRA de rango 16 entrenado por THOX.ai sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. El autor lo presenta como el modelo asistente de la gama ThoxMini, orientado a despliegue local y en dispositivo, y lo distribuye junto con una cuantizacion GGUF Q4_K_M dentro del mismo repositorio, de modo que la build ejecutable se entrega completa sin pasos de conversion adicionales.

El ajuste se realizo mediante SFT sobre un corpus de 1.565 ejemplos de instruccion redactados por THOX. El modelo hereda del base una arquitectura transformer decoder-only de aproximadamente 3.000 millones de parametros y una ventana de contexto de 128.000 tokens (segun las especificaciones publicadas por Meta para Llama 3.2 3B Instruct); el adaptador en si anade unos 97 MB de pesos sobre el modelo base.

Su relevancia actual es acotada pero concreta: es un ejemplo de fine-tuning ligero y publicacion abierta sin gating, con dos rutas de carga claras (Transformers + PEFT con el adaptador, o el GGUF empaquetado via Ollama y llama.cpp) y una licencia Llama 3.2 que condiciona el uso comercial. No compite en rendimiento con modelos frontera; su interes esta en el patron de distribucion local-first y en la trazabilidad de lo que contiene el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptador LoRA de rango 16 |
| Parametros totales | 3B (modelo base); adaptador LoRA: aproximadamente 97 MB en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; otras cuantizaciones no disponibles en el repositorio |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Llama 3.2 Community License (Copyright Meta Platforms, Inc.) |
| Formato de pesos | Safetensors (adaptador LoRA) y GGUF Q4_K_M (build ejecutable) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por LoRA de rango 16 sobre Llama-3.2-3B-Instruct, un transformer decoder-only denso de Meta con atencion por grupos (GQA) y tokenizador propio de la familia Llama 3. El adaptador modifica los pesos del base sin reentrenar la totalidad de la red, lo que explica su tamano reducido (97.307.544 bytes) frente a los aproximadamente 2 GB del GGUF cuantizado a Q4_K_M (2.019.373.952 bytes). El repositorio incluye tambien el tokenizer y la plantilla de chat en formato jinja.

El entrenamiento consistio en SFT sobre un corpus de 1.565 ejemplos de instruccion redactados por THOX. No se documentan en la informacion disponible el numero total de tokens vistos, la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se detallan hiperparametros de entrenamiento mas alla del rango del adaptador. La innovacion tecnica destacable no esta en la arquitectura, sino en el empaquetado: adaptador y GGUF conviven en un unico repositorio publico y sin gating, con hashes SHA-256 publicados para cada fichero.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, reforzado por el ajuste SFT sobre el corpus de THOX.
- Ejecucion local en dispositivo gracias al GGUF Q4_K_M empaquetado y a la publicacion en Ollama como Thox-ai/thoxllama-3b.
- Dos rutas de integracion: carga del adaptador con Transformers + PEFT o ejecucion del GGUF con Ollama, llama.cpp o Llama.
- Soporte de plantilla de chat propia (chat_template.jinja) para formateo de conversaciones multi-turno.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en dispositivo: el GGUF Q4_K_M de aproximadamente 2 GB permite ejecutar el modelo en equipos con recursos limitados sin conexion a red, lo que encaja con el enfoque local-first declarado por el autor.
- Prototipado rapido de asistentes conversacionales en ingles: la carga via Ollama con un unico comando reduce el tiempo desde la instalacion hasta la primera inferencia.
- Fine-tuning incremental sobre dominio propio: al ser un adaptador LoRA, sirve como punto de partida para nuevos ajustes de bajo coste sin tocar los pesos completos del base.
- Evaluacion comparativa de adaptadores: util en experimentos que midan el efecto de un SFT pequeno (1.565 ejemplos) frente al modelo base sin ajustar.
- Despliegue en entornos con requisitos de auditabilidad: los hashes SHA-256 publicados de cada fichero permiten verificar la integridad de los pesos descargados en pipelines internos.
- Educacion y demostraciones tecnicas: su tamano y su licencia conocida lo hacen manejable para talleres sobre LoRA, cuantizacion GGUF y despliegue con llama.cpp.
- Integracion en aplicaciones de escritorio o edge con presupuesto de memoria ajustado: la cuantizacion Q4_K_M reduce la huella frente a los pesos en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M: en torno a 2-3 GB, considerando los 2,02 GB de pesos mas overhead de contexto y runtime (estimacion, no publicada por el autor).
- Para cargar el adaptador LoRA junto al base en precision bf16/fp16 se requiere el modelo base completo, con una huella aproximada de 6-7 GB, mas el adaptador de 97 MB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) para el GGUF; A100 o H100 no son necesarias para este tamano y solo tendrian sentido en despliegues por lotes a gran escala.
- Cabe en GPU consumer: si, con el GGUF Q4_K_M en tarjetas de 4-8 GB; la ruta del adaptador con el base completo requiere al menos 8 GB.
- Opciones de despliegue: Ollama (Thox-ai/thoxllama-3b), llama.cpp, Llama, y Transformers + PEFT para el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxMini-3B (ThoxLlama-3B) | 3B + LoRA r16 | 128.000 tokens (heredado) | Safetensors (adaptador) + GGUF Q4_K_M | Llama 3.2 Community License | SFT sobre 1.565 ejemplos; publicado sin gating |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Safetensors, GGUF | Llama 3.2 Community License | Modelo base sin ajuste; referencia directa |
| ThoxMini-Phi4Mini | No disponible | No disponible | No disponible | No disponible | Flagship de la misma gama ThoxMini, segun la model card |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus de ajuste es muy reducido (1.565 ejemplos), lo que limita la especializacion real del adaptador y aumenta el riesgo de sobreajuste a los estilos del dataset de THOX.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al del base.
- Riesgo de alucinacion inherente a un modelo de 3B: adecuado para tareas asistivas, no para dominios que exijan precision factual alta sin verificacion.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y una politica de uso aceptable que el usuario debe cumplir; no es una licencia permisiva tipo Apache o MIT.
- La model card incluye notas del fundador y de la Chief Agentic Officer que son material promocional y no constituyen especificaciones tecnicas verificables.
- No se publican resultados de evaluacion medidos; la card indica que los resultados se imprimen cuando se miden, pero en la informacion disponible no aparece ninguno.
- El nombre del repositorio (ThoxMini-3B) difiere del nombre comercial usado en la card (ThoxLlama-3B), lo que puede generar confusion al referenciar el modelo.
- El alcance del recuento de parametros figura como no verificado en la informacion de Hugging Face; no debe inferirse el tamano real de los pesos a partir de ese dato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Pagina en Ollama: Thox-ai/thoxllama-3b (referenciada en la model card)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy/
- Paper de Llama 3 (familia de modelos): https://arxiv.org/abs/2407.21783
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de PEFT: https://huggingface.co/docs/peft
