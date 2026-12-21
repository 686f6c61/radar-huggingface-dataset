# willtheorangeguy/wan-after-hours-qwen2.5-7b-pilot

## Resumen

`wan-after-hours-qwen2.5-7b-pilot` es un adaptador LoRA experimental publicado por el usuario willtheorangeguy sobre el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`. Su proposito es generar dialogos ficticios con dos presentadores de un programa de tecnologia, imitando el estilo de conversaciones de un podcast. No es un modelo autonomo: requiere cargar el adaptador junto al modelo base Qwen2.5-7B-Instruct.

El adaptador se entreno durante una epoca sobre 105 intercambios etiquetados automaticamente a partir de 8 episodios, por lo que el volumen de datos es muy reducido y las etiquetas presentan imperfecciones reconocidas por el autor. El repositorio ocupa 0,2 GB e incluye pesos PEFT en safetensors y una version en GGUF pensada para usarse con llama.cpp y la opcion `--lora`.

Su relevancia es limitada: se trata de un experimento de dominio muy acotado, en ingles, sin licencia declarada y sin benchmarks publicados. Resulta util como ejemplo de QLoRA aplicado a datos de audio transcritos, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-7B-Instruct (transformer decoder-only, base Qwen2) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en safetensors y GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT) y GGUF (`adapter.gguf`) |
| Modelo base | unsloth/Qwen2.5-7B-Instruct-bnb-4bit |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con QLoRA sobre una version cuantizada a 4 bits de Qwen2.5-7B-Instruct. Qwen2.5-7B-Instruct es un transformer decoder-only de 7.000 millones de parametros con atencion por ventanas deslizantes y RoPE, pero la ficha del adaptador no detalla hiperparametros de LoRA (rango, alpha, modulos objetivo) ni la configuracion exacta de entrenamiento.

El entrenamiento consistio en una epoca sobre 105 intercambios etiquetados automaticamente procedentes de 8 episodios de audio. El autor advierte que las ventanas de audio y las etiquetas son imperfectas y que los datos de entrenamiento no se incluyen en el repositorio. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion tecnica es minima: se trata de un ajuste fino supervisado de bajo rango sobre un corpus pequeno y especifico.

## Capacidades

- Generacion de texto en ingles con formato de dialogo entre dos presentadores ficticios.
- Produccion de turnos concisos cuando se le indica explicitamente el numero de turnos en el prompt.
- Capacidad heredada del modelo base Qwen2.5-7B-Instruct para razonamiento, codigo y matematicas, aunque el adaptador puede degradar estas habilidades fuera del dominio entrenado.
- Soporte de tool calling y function calling heredado del modelo base, no verificado tras el ajuste.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de guiones ficticios para podcasts de tecnologia: el adaptador produce dialogos de dos voces a partir de un tema y una lista de presentadores, util para prototipos de contenido o pruebas de formato.
- Simulacion de conversaciones para evaluacion de sistemas de dialogo: sirve como generador de turnos sinteticos en ingles para probar pipelines de atencion al cliente o asistentes conversacionales.
- Pruebas de carga de adaptadores PEFT: ejemplo practico para validar flujos de carga con `peft` y con llama.cpp usando `--lora`.
- Experimentos academicos con QLoRA sobre datos transcritos de audio: permite reproducir el pipeline de etiquetado automatico y evaluar el impacto de datos ruidosos.
- Generacion de contenido de entretenimiento en ingles: creacion de parodias o dialogos ficticios con aviso explicito de que no representan a personas reales.
- Investigacion sobre memorizacion en adaptadores LoRA: el autor recomienda revisar el texto generado en busca de frases memorizadas, lo que convierte al modelo en un caso de estudio util.
- Prototipado rapido de asistentes con estilo conversacional informal: puede servir como base para iterar prompts antes de entrenar adaptadores mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base Qwen2.5-7B-Instruct en 4 bits requiere aproximadamente 4-5 GB de VRAM, y en FP16 en torno a 14-15 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para el modelo base en precision completa; GPUs consumer con 8-12 GB pueden ejecutar la version cuantizada a 4 bits.
- Cabe en GPU consumer: si, con cuantizacion 4 bits en GPUs de 8 GB o superiores.
- Opciones de despliegue: llama.cpp con `--lora` y el archivo `adapter.gguf`; PEFT con transformers y el modelo base; vLLM y TGI no soportan adaptadores LoRA de forma directa sin configuracion adicional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wan-after-hours-qwen2.5-7b-pilot | Adaptador LoRA sobre 7B | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7B | 128K tokens (segun documentacion de Qwen) | Apache 2.0 (segun documentacion de Qwen) | Ampliamente disponible |
| Llama 3.1 8B Instruct | 8B | 128K tokens | Llama 3.1 Community License | Ampliamente disponible |
| Mistral 7B Instruct | 7B | 32K tokens | Apache 2.0 | Ampliamente disponible |

El adaptador no es directamente comparable con modelos completos porque no funciona de forma autonoma. Frente a Qwen2.5-7B-Instruct, su unica diferencia es la especializacion en dialogos ficticios de podcast, con un corpus de entrenamiento muy pequeno que probablemente degrada el rendimiento general del modelo base.

## Limitaciones y advertencias

- El adaptador se entreno con solo 105 intercambios y etiquetas automaticas imperfectas, lo que limita su generalizacion.
- Riesgo alto de alucinacion y de reproducir fragmentos de dialogo memorizado; el autor recomienda revisar el texto antes de compartirlo.
- No es un modelo autonomo: requiere el modelo base Qwen2.5-7B-Instruct y el tokenizer correspondiente.
- Licencia no declarada, lo que impide determinar si el uso comercial esta permitido.
- Soporte limitado al ingles.
- Los datos de entrenamiento no se incluyen, lo que dificulta la auditoria.
- El contenido generado es ficticio y no debe atribuirse a los presentadores reales.
- Sin benchmarks publicados, no hay evidencia cuantitativa de calidad.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/wan-after-hours-qwen2.5-7b-pilot
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Repositorio Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
