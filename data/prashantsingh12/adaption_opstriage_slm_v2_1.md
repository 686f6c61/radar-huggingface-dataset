# prashantsingh12/adaption_opstriage_slm_v2_1

## Resumen

`adaption_opstriage_slm_v2_1` es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3-4B-Base`, un transformer denso de 4.000 millones de parametros. Lo publica el usuario `prashantsingh12` y su entrenamiento se ha realizado con AutoScientist de Adaption Labs sobre el conjunto de datos OpsTriage-SLM-v2.1, orientado a tareas de triaje operativo en el dominio de tecnologia.

El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3-4B-Base y aplicar los pesos LoRA (rango 16, alpha 32) sobre las proyecciones de atencion y MLP. El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los tensores del adaptador en formato safetensors, guardados en FP32 a partir de los pesos maestros.

Su relevancia es limitada pero ilustrativa: se trata de un ejemplo de adaptacion ligera y de bajo coste (789 filas de entrenamiento, 3 epocas) que reporta una tasa de victoria del 85 % frente al modelo base en el dominio de tecnologia. No incluye pesos fusionados ni cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer denso de 4B de parametros con atencion estandar y sin mezcla de expertos. El ajuste se realiza con LoRA de rango 16 y alpha 32, sin dropout, sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento es de tipo SFT en precision mixta BF16, con pesos maestros LoRA en FP32 que se exportan directamente en FP32.

Los hiperparametros registrados incluyen 3 epocas, learning rate 5e-5 con scheduler coseno (0,5 ciclos), warmup ratio 0,05, weight decay 0,01, `max_grad_norm` 1, `batch_size` en modo maximo y `train_on_inputs` desactivado. Se realizaron 5 evaluaciones durante el entrenamiento. El conjunto de datos consta de 789 filas adaptadas, con una distribucion de dominio del 100 % en tecnologia y 0 % en ciencia, en formato de chat.

## Capacidades

- Generacion de texto en ingles sobre el dominio de triaje operativo y tecnologia.
- Ajuste fino ligero sobre el modelo base para respuestas especializadas en el dominio de entrenamiento.
- Hereda las capacidades generales del modelo base Qwen3-4B-Base (razonamiento basico, codigo y matematicas), aunque no se documentan evaluaciones especificas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Triaje de incidencias tecnicas: el adaptador se ha entrenado especificamente sobre datos de OpsTriage, por lo que puede clasificar y priorizar tickets operativos en ingles con un estilo ajustado al dominio.
- Asistente interno de soporte IT: integrado sobre Qwen3-4B-Base, puede responder consultas repetitivas de operaciones con un coste de inferencia bajo al ejecutarse en GPU de gama media.
- Enrutamiento de peticiones en un helpdesk: el modelo puede etiquetar la categoria y urgencia de una solicitud entrante antes de derivarla a un equipo humano.
- Prototipado rapido de asistentes de dominio: al ser un adaptador LoRA de 0,1 GB, permite experimentar con especializaciones sobre el mismo modelo base sin duplicar los 4B de parametros.
- Evaluacion de tecnicas de adaptacion ligera: util como referencia para comparar el efecto de SFT con LoRA frente al modelo base en tareas de triaje.
- Generacion de resumenes de incidencias: puede condensar descripciones largas de tickets en informes breves en ingles para revision posterior.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 85 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de victoria frente al modelo base en el dominio de tecnologia sobre un conjunto de test held-out y un conjunto de test especifico de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 (RTX 3070/4060 Ti 8 GB en adelante) y en tarjetas de 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: transformers con PEFT (fusionando con `merge_and_unload`), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_opstriage_slm_v2_1 (adaptador LoRA) | 4B base + LoRA r16 | no disponible | 85 % win rate vs base en tecnologia | other | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible | referencia base | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA de dominio publicos sobre Qwen3-4B | 4B base + LoRA | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; las cifras de modelos comparables no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con 789 filas y en un unico dominio (tecnologia), por lo que la generalizacion fuera de ese ambito es muy limitada.
- Solo soporta ingles segun la metadata del modelo.
- Riesgo de alucinacion inherente al modelo base Qwen3-4B-Base; el ajuste SFT no elimina este comportamiento.
- La licencia es "other": es necesario revisar los terminos exactos del repositorio antes de un uso comercial.
- El adaptador no incluye pesos fusionados ni cuantizaciones; el despliegue requiere cargar el modelo base por separado.
- No se documentan evaluaciones de seguridad, sesgos ni comportamiento en conversaciones multi-turno.
- El conjunto de evaluacion es pequeno y especifico, por lo que el 85 % de win rate no debe extrapolarse a produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prashantsingh12/adaption_opstriage_slm_v2_1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
