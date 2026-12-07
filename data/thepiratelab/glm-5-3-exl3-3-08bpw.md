# thepiratelab/GLM-5.3-EXL3-3.08bpw

## Resumen

GLM-5.3-EXL3-3.08bpw es una distribucion cuantizada del modelo base zai-org/GLM-5.3, publicada por thepiratelab. No se trata de un modelo entrenado desde cero, sino de un empaquetado de serving que combina los tensores no expertos en precision original (directorio `base/`) con los shards de expertos cuantizados en formato EXL3 a 3.08 bits por peso (directorio `exl3/`), pensado para servir el modelo con vLLM-Moet sobre GPUs NVIDIA Blackwell de arquitectura sm_120.

La relevancia de esta publicacion es operativa: el autor documenta un perfil de despliegue para cuatro RTX PRO 6000 con una ventana de contexto declarada de 750K tokens y metricas de rendimiento en hardware concreto (118 tokens/s con concurrencia 1, 646 con concurrencia 32, 2.7K PF y 750K de contexto, con 839K de KV cache en GPU mediante Exl3Arena). El repositorio ocupa 322.7 GB, coherente con un modelo de gran tamano cuantizado a baja precision.

La licencia declarada es MIT, heredada del modelo base segun los metadatos, y el formato de pesos es safetensors con cuantizacion EXL3. No hay informacion publicada sobre el numero de parametros totales, la composicion del dataset de entrenamiento ni los idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-5.3; el pack usa vLLM-Moet y cuantizacion EXL3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 750K tokens (perfil declarado de serving); 839K de GPU KV cache |
| Tipos de cuantizacion | EXL3 MUL1 a 3.08 bits por peso; tensores no expertos en `base/` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (indexado con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-5.3, del que no se proporcionan detalles de arquitectura, numero de parametros ni datos de entrenamiento en la informacion disponible. El empaquetado de thepiratelab separa los tensores no expertos, el tokenizer y el `config.json` en `base/`, y los shards de expertos cuantizados en `exl3/`, lo que sugiere una arquitectura con componentes tipo mezcla de expertos (MoE), aunque no se confirma explicitamente.

La innovacion tecnica del pack es la cuantizacion EXL3 a 3.08 bpw combinada con el stack vLLM-Moet, que permite servir el modelo en cuatro GPUs Blackwell (sm_120) con un perfil de contexto de 750K tokens. El autor menciona una tecnica de gestion de KV cache llamada Exl3Arena con 839K de capacidad en GPU. No hay informacion sobre el proceso de entrenamiento, RLHF, DPO ni composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base GLM-5.3, sin detalle publicado en la informacion disponible.
- Codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Agentes y razonamiento multi-paso: el pack incluye un prompt de agente para despliegue, pero no se documentan capacidades de agente del modelo en si.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Serving de contexto largo en produccion: el perfil declarado de 750K tokens permite procesar documentos extensos, historiales de conversacion largos o bases de codigo completas en una sola pasada, desplegando el pack con vLLM-Moet en cuatro RTX PRO 6000.
- Despliegue en infraestructura Blackwell: el pack esta optimizado para sm_120, por lo que encaja en clusters con GPUs de nueva generacion donde se quiera maximizar la relacion contexto/memoria mediante cuantizacion EXL3 a 3.08 bpw.
- Evaluacion de modelos GLM-5.3 a bajo coste de memoria: investigadores que quieran probar el modelo base sin disponer de la VRAM necesaria para pesos en precision completa pueden usar esta version cuantizada.
- Reproduccion de benchmarks de serving: las metricas publicadas (118 C=1, 646 C=32) permiten comparar el rendimiento de vLLM-Moet frente a otros stacks en el mismo hardware.
- Automatizacion de despliegue con agentes de codigo: el prompt incluido permite que herramientas como Cursor, Claude Code o Codex ejecuten el despliegue completo, util para laboratorios que gestionan infraestructura de forma automatizada.
- Experimentacion con cuantizacion EXL3: el pack sirve como referencia para estudiar el impacto de 3.08 bpw en calidad y latencia sobre un modelo de gran tamano.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---|
| Throughput C=1 | 118 tokens/s |
| Throughput C=32 | 646 tokens/s |
| PF | 2.7K |
| Contexto | 750K tokens |
| GPU KV cache | 839K (Exl3Arena) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 322.7 GB, por lo que se necesita un conjunto de GPUs con al menos esa capacidad agregada; el perfil documentado usa cuatro RTX PRO 6000.
- GPUs recomendadas: NVIDIA RTX PRO 6000 (Blackwell, sm_120) en configuracion de cuatro tarjetas; otras GPUs Blackwell podrian funcionar, pero no se documentan.
- Cabe en consumer GPU: no en una sola; requiere multiples GPUs de gama profesional o数据中心.
- Opciones de despliegue: vLLM-Moet (stack especifico del autor), imagen Docker `ghcr.io/kacper-daftcode/vllm-moet:glm53-exl3-r1`, script `run-glm53-exl3.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 118 tokens/s con concurrencia 1 y 646 tokens/s con concurrencia 32 en el hardware de referencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El pack esta disenado especificamente para NVIDIA Blackwell (sm_120); no funcionara en arquitecturas anteriores sin adaptacion.
- La cuantizacion a 3.08 bpw puede degradar la calidad respecto al modelo base en precision completa; no se han publicado evaluaciones de calidad.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del modelo base.
- La licencia MIT se declara en los metadatos, pero conviene verificar las condiciones del modelo base zai-org/GLM-5.3 antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- El despliegue requiere seguir una receta concreta y una imagen Docker especifica; desviarse de ella puede romper la compatibilidad.
- No se documentan requisitos de version de CUDA, driver ni vLLM mas alla de la imagen Docker indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thepiratelab/GLM-5.3-EXL3-3.08bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Receta y prompt de agente: https://thepiratelab.com/recipes/glm53-exl3-4xpro6000
- Stack de serving vLLM-Moet: https://github.com/kacper-daftcode/vLLM-Moet
- Imagen Docker: ghcr.io/kacper-daftcode/vllm-moet:glm53-exl3-r1
