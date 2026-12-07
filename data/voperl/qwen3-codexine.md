# voperl/Qwen3-Codexine

## Resumen

Qwen3-Codexine es un adaptador LoRA publicado por el usuario voperl sobre el modelo base Qwen/Qwen3-8B, orientado especificamente a la generacion de codigo Python. El autor lo entrena en dos fases: primero un ajuste supervisado (SFT) sobre 15.000 trazas sinteticas de codigo (correccion de bugs, modificacion, generacion y peticiones vagas, con cadenas de razonamiento y tool calling), y despues un refuerzo con GRPO y recompensa verificable (RLVR) sobre 997 problemas de programacion con tests de entrada/salida ocultos ejecutados en sandbox.

El modelo no introduce arquitectura nueva: hereda el transformer denso de Qwen3-8B (8.000 millones de parametros, contexto largo, modo thinking nativo) y anade un adaptador PEFT de rango 16 sobre las siete proyecciones de atencion y MLP. El objetivo declarado es que el modelo responda de forma breve, en formato no-think, y devuelva un unico bloque de codigo Python que pase tests ocultos, en lugar de largas cadenas de razonamiento.

Es relevante como ejemplo de pipeline RLVR reproducible con herramientas abiertas (Unsloth, TRL GRPOTrainer, vLLM) y como caso practico de especializacion de un modelo generalista de 8B hacia tareas de codigo verificable. El repositorio es pequeno (0,2 GB) porque solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) + adaptador LoRA r=16 sobre las 7 proyecciones |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); el adaptador LoRA es de rango 16, numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (segun metadatos de Hugging Face; la model card esta redactada en ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con modo thinking nativo y soporte de tool calling. Sobre el se aplica un adaptador LoRA de rango 16 en las siete proyecciones (atencion y MLP), entrenado en dos etapas. La primera es un SFT sobre 15.000 trazas sinteticas que cubren cuatro tipos de tarea (bugfix, modify, codegen y peticiones vagas), con plantilla de chat de Qwen3 y cadenas think de aproximadamente 450 tokens. La segunda es un RLVR con GRPO sobre 997 problemas del dataset open-r1/verifiable-coding-problems-python, filtrados con un criterio estricto: la solucion canonica debe pasar el 100% de los tests ocultos (supervivencia de aproximadamente el 50% tras descartar soluciones Python 2, tests rotos y problemas sin casos ocultos).

La recompensa combina comparacion de salida en tres niveles (exacta, por tokens y numerica con tolerancia 1e-6), tasa de exito parcial sobre casos ocultos, bonus por solucion completa y una pequena recompensa de formato. Los ejemplos publicos del enunciado se excluyen de la recompensa para evitar atajos de hardcoding. El entrenamiento RL se realizo en formato no-think, con generaciones de 70 a 600 tokens, LoRA r=16, learning rate 5e-6, beta 0.0, temperatura 0.7 y 4-8 generaciones por prompt. La infraestructura fue Unsloth + TRL GRPOTrainer con vLLM para los rollouts, y el entrenamiento completo se ejecuto en una RTX PRO 6000 (Blackwell) tras un piloto de 30 pasos en una RTX L4.

## Capacidades

- Generacion de codigo Python en un unico bloque, en formato no-think y con respuestas breves.
- Correccion de bugs y modificacion de codigo existente (capacidades adquiridas en la fase SFT).
- Resolucion de problemas de programacion competitiva con entrada/salida estandar (stdin/stdout).
- Razonamiento matematico basico implicito en los problemas de codigo (comparacion numerica con tolerancia 1e-6).
- Soporte de tool calling y cadenas de razonamiento, adquirido en SFT aunque el autor advierte que el RL posterior puede haber desplazado este comportamiento.
- Uso del sufijo `/no_think` para forzar respuestas cortas sin cadena de razonamiento larga.
- Capacidades multilingues limitadas: los metadatos solo declaran ingles, aunque el modelo base Qwen3-8B es multilingue.

## Casos de uso

- Generacion de funciones Python para pipelines de datos: el modelo devuelve un bloque de codigo unico y corto, adecuado para insertar directamente en un script o notebook sin postprocesado extenso.
- Correccion automatica de bugs en repositorios: dado un fragmento defectuoso y una descripcion, el adaptador fue entrenado especificamente en tareas de bugfix y puede proponer parches acotados.
- Resolucion de ejercicios de programacion en plataformas de evaluacion automatica: el entrenamiento RLVR con tests ocultos lo hace adecuado para entornos tipo juez online con entrada/salida estandar.
- Asistente de coding en IDE con respuestas rapidas: al operar en modo no-think con generaciones de 70-600 tokens, la latencia es baja y encaja en autocompletado o chat ligero.
- Generacion de tests unitarios a partir de enunciados: puede producir codigo que consuma stdin y escriba stdout, reutilizable como esqueleto de pruebas.
- Prototipado de agentes de codigo con tool calling: la fase SFT incluyo tool calling, por lo que puede integrarse en flujos que invoquen un interprete o un ejecutor de codigo, aunque el autor advierte de posible regresion tras el RL.
- Fine-tuning posterior como base de investigacion: al ser un adaptador LoRA pequeno y con licencia Apache 2.0, sirve como punto de partida para experimentos RLVR en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la evolucion de la recompensa durante el piloto de GRPO:

| Metrica | Valor |
|---|---|
| Recompensa media movil (MA5) al inicio del piloto | +0.09 |
| Recompensa media movil (MA5) tras 30 pasos GRPO | +0.52 |
| Pasos del piloto | 30 (RTX L4) |
| Entrenamiento completo | RTX PRO 6000 (Blackwell) |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen3-8B completo.
- VRAM estimada para el modelo base en FP16: aproximadamente 16 GB; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones estandar para un modelo denso de 8B, no publicadas por el autor).
- GPU recomendadas: A100, H100 o RTX PRO 6000 para entrenamiento o inferencia en precision completa; RTX 4090, RTX 3090 o L4 para inferencia cuantizada.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el modelo base a 8 o 4 bits.
- Opciones de despliegue: transformers con PEFT, vLLM (usado por el autor para los rollouts), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; TGI no esta documentado para este adaptador.
- Latencia y throughput: no disponibles. El autor indica generaciones de 70-600 tokens en modo no-think, lo que sugiere respuestas rapidas, pero no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Codexine (este) | 8B + LoRA r=16 | no disponible | Codigo Python con RLVR | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Modelo generalista con thinking | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B | 7B | no disponible | Codigo, entrenamiento supervisado | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite | 16B (2,4B activos, MoE) | no disponible | Codigo, MoE | Licencia propia | Hugging Face |

La comparacion con Qwen2.5-Coder-7B y DeepSeek-Coder-V2-Lite es orientativa por categoria (modelos de codigo de tamano similar); no hay benchmarks publicados de Qwen3-Codexine que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El RLVR se entreno solo con tareas stdin/stdout; en otros dominios (tool calling, revisiones de codigo extensas) el comportamiento puede degradarse respecto a la fase SFT.
- La recompensa se basa en tests, no en la correccion del razonamiento: el modelo puede acertar con cadenas de pensamiento imprecisas.
- El entrenamiento RL se hizo en formato no-think; forzar cadenas de razonamiento largas puede dar resultados fuera de distribucion.
- Los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion en APIs, librerias y funciones inexistentes, comun en modelos de codigo de este tamano.
- Sesgos heredados del modelo base Qwen3-8B y del dataset sintetico de SFT, no documentados por el autor.
- La model card esta en ruso y el ejemplo de codigo referencia un ID de modelo distinto ("voperl/Qwen3-8B-Code"), lo que puede causar errores de carga; debe usarse el ID correcto del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene solo 60 descargas y 1 like, por lo que la validacion comunitaria es practicamente nula.
- El repositorio contiene unicamente el adaptador; es obligatorio cargar Qwen/Qwen3-8B y aplicar el PEFT, o fusionar los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voperl/Qwen3-Codexine
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de RLVR: https://huggingface.co/datasets/open-r1/verifiable-coding-problems-python
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- TRL (GRPOTrainer): https://github.com/huggingface/trl
- vLLM (motor de rollouts): https://github.com/vllm-project/vllm
