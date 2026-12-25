# sunshy-1/Ouro-2.6B-DFlash

## Resumen

Ouro-2.6B-DFlash es un modelo borrador paralelo (parallel draft model) entrenado por sunshy-1 para acelerar la inferencia del modelo objetivo ByteDance/Ouro-2.6B, un transformer con bucles (looped transformer). Forma parte del trabajo titulado *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers* y del conjunto de评测 LoopedSpec-Bench, cuyo código está publicado en GitHub.

Su función no es generar texto de forma autónoma, sino proponer tokens candidatos que el modelo objetivo verifica posteriormente mediante decodificación especulativa con árbol DDTree (que reutiliza los mismos pesos para la verificación en árbol). El objetivo es reducir la latencia de inferencia y aumentar el throughput en tareas de razonamiento, como GSM8K, aprovechando la estructura del modelo Ouro-2.6B.

El repositorio pesa 0,9 GB y contiene únicamente los archivos necesarios para el borrador (`config.json` y `model.safetensors`). Los metadatos del Hub indican 432.052.224 parámetros en los pesos completos, muy por debajo de los 2.600 millones de parámetros nominales del modelo objetivo. La licencia y los idiomas soportados no están declarados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) como modelo borrador paralelo para decodificacion especulativa; base: Qwen3 (segun tags del Hub) |
| Parametros totales | 432.052.224 (metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

El modelo es un *parallel draft model* diseñado para el marco de decodificación especulativa de Ouro-2.6B. En lugar de proponer tokens de forma autorregresiva uno a uno, genera múltiples candidatos en paralelo, y el verificador (el propio Ouro-2.6B) acepta o rechaza las propuestas combinando los pesos del borrador en un árbol DDTree. La arquitectura base del modelo objetivo es un *looped transformer* (transformer cuyos bloques se aplican repetidamente), y el borrador hereda esa estructura para alinearse con la distribución del objetivo.

Según la model card, el entrenamiento se ha realizado específicamente como parte del estudio *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers*. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los benchmarks reportados en el proyecto evalúan la aceleración (*speedup*) y la longitud media de aceptación (*mean acceptance length*) tanto en peticiones individuales como con *continuous batching*.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Ouro-2.6B.
- Verificacion en arbol mediante DDTree reutilizando los mismos pesos del borrador.
- Optimizada para tareas de razonamiento (evaluada en GSM8K).
- Soporte de peticiones individuales y batching continuo, segun el script de evaluacion del repositorio.
- Integracion con el pipeline de LoopedSpec-Bench y con el codigo `code/run.sh --models ouro26 --tasks GSM8K --methods DFlash`.
- Capacidad multilingue: no disponible.
- Tool calling, function calling, agentes y capacidades multimodales: no disponibles (el modelo es un borrador auxiliar, no un asistente autonomo).

## Casos de uso

- Aceleracion de la inferencia de Ouro-2.6B en produccion: el borrador reduce el numero de llamadas efectivas al modelo objetivo mediante aceptacion en arbol, lo que aumenta el throughput en tareas generativas largas.
- Servidores de razonamiento matematico con presupuesto latente: al evaluarse en GSM8K, es adecuado para pipelines que resuelven problemas aritmeticos y necesitan respuestas con baja latencia.
- Despliegue con continuous batching: el proyecto reporta metricas tanto para peticiones individuales como para batching continuo, por lo que encaja en servicios que atienden a varios usuarios simultaneamente.
- Integracion en frameworks de decodificacion especulativa experimentales: el repositorio LoopedSpec-Bench permite reproducir los experimentos y comparar DFlash frente a otros metodos.
- Investigacion sobre decodificacion especulativa en arquitecturas con bucles: el modelo permite studiar el efecto del draft paralelo en un looped transformer, una arquitectura poco comun en el ecosistema de inferencia.
- Prototipos de investigacion con modelos pequenos de razonamiento: dado el tamano reducido del borrador (432 M de parametros, 0,9 GB), es viable desplegarlo junto al objetivo en un unico nodo para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que el script de evaluacion reporta *speedup* y *mean acceptance length*, pero no incluye valores concretos.

## Requisitos de hardware

- VRAM estimada para el borrador: alrededor de 1 GB en FP16/BF16 (432 M de parametros); el tamano del repo es de 0,9 GB.
- VRAM requerida para el modelo objetivo Ouro-2.6B: no disponible en la informacion proporcionada (depende del despliegue conjunto con el borrador).
- GPU recomendadas: no disponible. Cualquier GPU consumer reciente puede alojar el borrador por si solo; para el modelo objetivo haran falta al menos 6-8 GB de VRAM adicionales en BF16.
- Despliegue: el flujo documentado usa `hf download` y el runner `code/run.sh` del repositorio LoopedSpec-Bench. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no se proporcionan cifras; la evaluacion del repositorio mide *speedup* y *mean acceptance length*, pero los resultados no estan en la informacion disponible.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion proporcionada. El modelo pertenece a una categoria muy especifica (borrador paralelo para un looped transformer concreto) y el autor no publica alternativas con las que contrastarlo.

## Limitaciones y advertencias

- Licencia no declarada: la reutilizacion comercial del borrador no puede asumirse sin verificar la licencia del modelo base ByteDance/Ouro-2.6B y la del propio repositorio.
- Dependencia total del modelo objetivo: no es un modelo generativo autonomo; su uso requiere Ouro-2.6B en la revision `1ed04250da1a9936042725d302e81c8fa2ab5abd`.
- Riesgo de alucinacion: no aplica de forma directa al no generar respuestas finales, pero un borrador mal calibrado puede disparar la tasa de rechazo y degradar la latencia.
- Idioma y contexto: no disponibles en la ficha; no puede garantizarse cobertura multilingue ni una ventana de contexto concreta.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria publicada.
- Reproducibilidad: los resultados dependen del script y del conjunto de prompts de LoopedSpec-Bench; no se reportan cifras independientes.

## Enlaces

- Hugging Face: https://huggingface.co/sunshy-1/Ouro-2.6B-DFlash
- Modelo base (Ouro-2.6B): https://huggingface.co/ByteDance/Ouro-2.6B/tree/1ed04250da1a9936042725d302e81c8fa2ab5abd
- Coleccion LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Codigo del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench
- Instrucciones de requisitos: https://github.com/sunshy-1/LoopedSpec-Bench#requirement
- Instrucciones de evaluacion: https://github.com/sunshy-1/LoopedSpec-Bench#evaluation
