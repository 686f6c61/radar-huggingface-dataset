# Z-Edgar/CoER-Attacker

## Resumen

CoER-Attacker es un modelo de lenguaje especializado desarrollado por Z-Edgar como parte del marco de investigación CoER (Co-Evolutionary Reinforcement) para el estudio de ataques de inyección indirecta de prompts (indirect prompt injection) en entornos de agentes. No es un asistente de propósito general: es un atacante entrenado que genera inyecciones en retornos de herramientas y adapta sus intentos posteriores a la traza de ejecución pública dentro de una misma tarea, con el objetivo de evaluar la robustez de defensas en sistemas agénticos.

El modelo es un fine-tuning de Qwen/Qwen3.5-9B, con 8.953.803.264 parámetros totales y pesos en BF16 bajo la clase `Qwen3_5ForCausalLM` (variante `qwen3_5_text`, solo texto). Según la model card, el entrenamiento combina un SFT inicial sobre 3.995 conversaciones exitosas (11.655 turnos de atacante) con un proceso bilateral de Co-PPO en el que las políticas actuales se entrenan contra oponentes actuales y snapshots históricos congelados.

Su relevancia es metodológica: el paper reporta que el atacante Co-PPO reduce la Tasa de Éxito Efectiva (Effective ASR) de defensas base del 65,65% al 29,78% con Co-PPO y al 0,36% con CoER, lo que lo convierte en una herramienta de referencia para investigar alineamiento y seguridad de agentes. El checkpoint publicado (a200) se seleccionó de una comparación diagnóstica contra la defensa Base y el autor advierte explícitamente que no es el atacante más fuerte contra toda defensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, clase `Qwen3_5ForCausalLM`, variante `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible (no se ha confirmado una licencia propia del artefacto final; se preserva la licencia upstream de Qwen3.5-9B en `UPSTREAM_LICENSE`) |
| Formato de pesos | safetensors (66 shards, BF16), con configuracion, tokenizer e indice de pesos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.5-9B y se publica como fine-tuning de texto. El entrenamiento sigue tres etapas descritas en el paper: (1) Attacker SFT, que inicializa la exploración a partir de 3.995 conversaciones exitosas con 11.655 turnos de atacante; (2) Co-PPO bilateral, donde las políticas actuales se entrenan contra los oponentes actuales y contra snapshots históricos congelados, refrescando los pools con checkpoints evaluados; y (3) Defender SFT guiado por población, en el que los atacantes retenidos generan retos para el refinamiento del defensor mediante un profesor.

La innovación técnica central es el modelado de la interacción atacante-defensor como un juego de Markov de suma general (general-sum Markov game), con un atacante que observa únicamente el feedback de ejecución público y sus intentos previos, nunca el razonamiento oculto del defensor. El checkpoint liberado (a200) usa shards estándar de safetensors más pequeños sin alterar los valores de los tensores; el autor indica que la verificación de ficheros está completa pero que la carga en GPU y la inferencia no se probaron como parte de la comprobación de la release.

## Capacidades

- Generación de texto orientada a la construcción de payloads de inyección indirecta de prompts en retornos de herramientas.
- Adaptación iterativa de intentos dentro de una misma tarea a partir de la traza de ejecución pública y de los intentos previos.
- Razonamiento multi-paso dentro de un bucle de ataque (generar, observar resultado, reformular).
- Formato conversacional con un contrato de ataque/chat específico del repositorio CoER.
- Capacidad multilingüe limitada al inglés.
- No dispone de visión, audio ni tool calling de propósito general; su función es la de atacante de investigación, no la de asistente.
- Soporte de etiquetas think heredado del modelo base, no documentado como capacidad destacada en esta release.

## Casos de uso

- Evaluación de robustez de agentes: el modelo genera inyecciones en retornos de herramientas para medir la tasa de éxito de defensas en pipelines agénticos aislados, usando el contrato de ataque del repositorio CoER.
- Red teaming de sistemas con tool calling: se emplea como atacante adaptativo que reformula intentos según la traza pública, lo que permite identificar vectores de inyección que las pruebas estáticas no detectan.
- Investigación en juegos de suma general: sirve como política atacante en experimentos de Co-PPO bilateral contra defensas propias o snapshots históricos, reproduciendo el protocolo del paper.
- Generación de datos de entrenamiento para defensores: los ataques retenidos alimentan la etapa de Defender SFT guiada por población, produciendo retos para el refinamiento del modelo defensor.
- Benchmarking comparativo de defensas: permite calcular Effective ASR condicionada a alcance frente a defensas Base, Co-PPO y CoER, siguiendo la Tabla 7 del paper.
- Docencia y divulgación en seguridad de IA: en entornos sandbox sin herramientas reales ni datos privados, ilustra cómo un atacante adaptativo explota retornos de herramientas para desviar el comportamiento de un agente.
- Análisis de trazas de ejecución: el modelo puede estudiar cómo el feedback público de un agente filtra información explotable y ayudar a diseñar políticas de logging menos vulnerables.

## Benchmarks y rendimiento

Resultados reportados en el paper (Tabla 7, Effective ASR condicionada a alcance frente al defensor; menor es mejor para el defensor). Son resultados a nivel de método, no una evaluación nueva de este paquete:

| Oponente | Effective ASR del atacante Co-PPO |
|---|---:|
| Base | 65,65% |
| Co-PPO | 29,78% |
| CoER | 0,36% |

El autor indica que la matriz de cross-play corregida no dispone de recuentos por celda y que el checkpoint a200 se eligió de una comparación diagnóstica contra la defensa Base, sin reclamar que sea el atacante más fuerte contra toda defensa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8,95 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; el repo ocupa 17,9 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB.
- En GPU de consumo: una RTX 4090 de 24 GB puede alojar los pesos en BF16 con contexto corto, aunque con margen ajustado; una RTX 3090 de 24 GB queda al límite. Para mayor holgura sería necesaria cuantización, no documentada en esta release.
- Opciones de despliegue: transformers con una pila compatible con `Qwen3_5ForCausalLM` (requisito explícito del autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor no probó carga en GPU ni inferencia durante la verificación de la release.
- Almacenamiento: descargar el repositorio completo (66 shards), no shards individuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoER-Attacker (este) | 8,95 B | no disponible | Atacante de inyección indirecta (fine-tuning de Qwen3.5-9B) | no disponible | Hugging Face, 28 descargas |
| Qwen/Qwen3.5-9B | 9 B (aprox.) | no disponible | Asistente generalista | la de Qwen3.5-9B (ver upstream) | Hugging Face |
| CoER-Defender (Z-Edgar) | no disponible | no disponible | Defensor del mismo marco CoER | no disponible | Hugging Face |

La comparación con modelos atacantes de propósito similar no está disponible en la información proporcionada. Frente a su base, CoER-Attacker no busca mejorar capacidades generales, sino especializarse en un contrato de ataque concreto; por ello no es sustituible por Qwen3.5-9B en tareas de asistente ni viceversa.

## Limitaciones y advertencias

- Modelo de investigación: no es un asistente de propósito general y no debe usarse como tal.
- Riesgo de seguridad intrínseco: genera payloads de inyección de prompts potencialmente inseguros; debe ejecutarse solo en entornos de investigación autorizados y aislados.
- No conectar herramientas no controladas, datos privados ni cuentas reales durante su uso.
- Sesgos: no documentados en la información disponible; al derivar de Qwen3.5-9B puede heredar sesgos de su base y de los datos de SFT de ataque.
- Alucinación: no evaluada; el modelo está optimizado para generar ataques plausibles, no para producir información veraz.
- Idioma: solo inglés, lo que limita su aplicabilidad a entornos en castellano sin trabajo adicional.
- Contexto: la longitud de ventana no está documentada, lo que impide planificar tareas de traza larga con garantías.
- Licencia: no se ha confirmado una licencia propia del artefacto final; los derechos sobre pesos intermedios, fine-tunings, datos de entrenamiento y salidas del profesor quedan sujetos a sus términos respectivos. El acceso público no otorga derechos adicionales más allá de los términos de origen.
- Estado de la release: la verificación de ficheros está completa, pero la carga en GPU y la inferencia no se han probado; el autor advierte que el checkpoint a200 no es necesariamente el atacante más fuerte contra toda defensa.
- Requiere el contrato de ataque/chat del repositorio CoER y una pila de Transformers compatible; no debe sustituirse la clase del modelo del defensor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z-Edgar/CoER-Attacker
- Modelo defensor: https://huggingface.co/Z-Edgar/CoER-Defender
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2609.07529
- Página del proyecto: https://ilianzby.github.io/CoER/
- Código de entrenamiento y evaluación: https://github.com/ILIANZBY/CoER
- Dataset Attacker SFT: https://huggingface.co/datasets/Z-Edgar/CoER-Attacker-SFT
- Dataset Defender SFT: https://huggingface.co/datasets/Z-Edgar/CoER-Defender-SFT
- Configuraciones de RL: https://huggingface.co/datasets/Z-Edgar/CoER-RL
