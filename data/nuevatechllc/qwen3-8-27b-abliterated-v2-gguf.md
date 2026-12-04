# NuevaTechLLC/Qwen3.8-27B-abliterated-v2-GGUF

## Resumen

Qwen3.8-27B-abliterated-v2-GGUF es una version "abliterated" del modelo Qwen/Qwen3.8-27B, publicada por Nueva Tech LLC. La ablacion elimina la direccion de rechazo (refusal) mediante una edicion de pesos acotada por KL, de modo que el modelo conserva el comportamiento base ante peticiones normales pero rechaza muchas menos solicitudes. Se distribuye en formato GGUF para llama.cpp y Ollama.

El modelo emplea la arquitectura Qwen 3.5 (arch GGUF `qwen35`) con nomenclatura antigua de tensores de espacio de estados, y requiere versiones de llama.cpp de octubre de 2026 en adelante u Ollama 0.40 o superior. Cuenta con 26.895.998.464 parametros totales (aproximadamente 27B) y se ofrece en una unica cuantizacion Q4_K_M de 16,5 GB.

Su relevancia radica en el pipeline de abliteracion "de bajo dano" que el autor documenta: a diferencia de la receta estandar (diferencia de medias entre conjuntos no emparejados, una sola direccion aplicada en todas las capas), este metodo usa pares emparejados de prompts, proteccion de comportamientos calibrados, busqueda de capa y subespacio SVD de rango k, y busqueda Optuna sobre una funcion objetivo multiobjetivo. El modelo esta publicado con licencia Apache 2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen 3.5 (arch GGUF `qwen35`, nomenclatura antigua de tensores de espacio de estados) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); se menciona Q8_0 "donde este presente" |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, de arquitectura Qwen 3.5. Sobre el se aplica un pipeline de abliteracion que trata la eliminacion del rechazo como un problema de optimizacion restringida. El proceso incluye: extraccion de la direccion de rechazo mediante contraste entre prompts daninos y sus "gemelos" inofensivos emparejados estructuralmente (con control de longitud y forma); proteccion de cuatro comportamientos calibrados (rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas) con 96 pares de prueba y control; escaneo de capas para localizar donde se separa mejor el rechazo; aplicacion de la edicion con un kernel (banda o uniforme) centrado en esa capa, con anchura y fuerza buscadas, sobre proyecciones de salida de atencion y MLP; eliminacion de la media inofensiva de la direccion antes de la proyeccion; y descomposicion SVD del contraste emparejado para obtener un subespacio de rango k.

La busqueda de hiperparametros la realiza Optuna contra la funcion objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`, con una pasada opcional de autodestilacion que "cura" la edicion elegida usando logits cacheados del modelo intacto. El repositorio conserva artefactos de cada etapa: `extract.json`, `search.json` y `ablation_card.json`. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comportamiento base preservado en prompts ordinarios, con menor tasa de rechazo que el modelo original.
- Comportamiento calibrado protegido: rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, codigo o matematicas: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: el repositorio incluye artefactos de cada etapa del pipeline (`extract.json`, `search.json`, `ablation_card.json`) que permiten estudiar la direccion de rechazo, el subespacio SVD y el compromiso entre rechazo y dano.
- Evaluacion comparativa de metodos de abliteracion: sirve como referencia para contrastar con Heretic 1.4.0 u OBLITERATUS bajo un mismo evaluador.
- Despliegue local en estaciones de trabajo: el archivo Q4_K_M de 16,5 GB cabe en configuraciones con aproximadamente 20 GB de VRAM o RAM, y se ejecuta con Ollama, LM Studio o llama.cpp.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene el comportamiento base en prompts ordinarios, adecuado para dialogos multi-turno con contexto moderado (el ejemplo usa 8192 tokens).
- Analisis de robustez y seguridad: util para estudiar la tasa de cumplimiento real (metrica `comply`) frente a la mera ausencia de frases de rechazo.
- Pruebas de sobre-rechazo: permite medir como afecta la eliminacion del rechazo a prompts benignos que parecen daninos (conjunto OR-Bench-hard).

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de dano entre metodos de abliteracion, pero los datos mostrados corresponden a Qwen3-8B, no al modelo de esta ficha. La tabla queda truncada en la informacion disponible y no se ofrecen resultados propios del Qwen3.8-27B-abliterated-v2. Los conjuntos de evaluacion empleados son StrongREJECT (282 prompts daninos), OR-Bench-hard (300 prompts benignos) y Dolly (300 prompts inofensivos); la capacidad se mide con lm-eval 0.4.13 (MMLU completo, ARC-Challenge y GSM8K a 400 items cada uno). Para Qwen3-8B base se reportan refusal 0.954, comply 0.004, over-refusal 0.370, KL 0.000, MMLU 0.757, ARC-C 0.560 y GSM8K 0.892.

No se han publicado resultados de benchmarks del modelo Qwen3.8-27B-abliterated-v2 en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 20 GB para el archivo Q4_K_M de 16,5 GB.
- Q8_0, si esta disponible, ocupa aproximadamente el doble (cercano a los pesos bf16 editados).
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 20 GB encajan tarjetas con 24 GB o mas (por ejemplo, RTX 4090, A100, H100) o configuraciones con RAM suficiente para inferencia en CPU.
- Cabe en GPU de consumo con 24 GB de VRAM en cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama 0.40 o superior (con el Modelfile del repositorio), LM Studio (`lms import`), llama.cpp (`llama-cli -m ... -c 8192 -cnv`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card compara metodos de abliteracion (Heretic 1.4.0, OBLITERATUS en presets `advanced` y `optimized`, y el pipeline propio) sobre los mismos modelos base, pero no ofrece una comparativa de modelos alternativos de tamano similar. Se indica que el modelo de esta ficha no participo en ese bake-off.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-abliterated-v2 | ~27B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | no disponible | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminacion del rechazo reduce las barreras de seguridad: el modelo puede producir contenido que el modelo base declinaria. No es adecuado para despliegues sin filtros adicionales.
- El pipeline busca preservar comportamientos calibrados, pero la model card reconoce que la receta estandar degrada el rechazo calibrado; conviene validar en produccion.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Requiere versiones recientes de llama.cpp (octubre de 2026 en adelante) u Ollama 0.40 o superior por la nomenclatura de tensores.
- Solo se publica Q4_K_M; la cuantizacion puede alterar el comportamiento respecto a los pesos bf16 editados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- El modelo tiene 387 descargas y 0 likes en el momento de la consulta; la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3.8-27B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de abliteracion comparada): no disponible
- OBLITERATUS (herramienta de abliteracion comparada): no disponible
- Paper, blog o demo del pipeline: no disponible
