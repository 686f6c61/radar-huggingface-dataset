# omsu-infosec/IaC-Kleene-Verifier-4B-LoRA

## Resumen

IaC-Kleene-Verifier-4B-LoRA es un adaptador LoRA de 4B parámetros construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el Departamento de Seguridad de la Información de la Universidad Estatal de Omsk (Dostoevsky Omsk State University, identificador `omsu-infosec`). Su propósito es verificar la alcanzabilidad de rutas de ataque en planes de Terraform (Infrastructure-as-Code) bajo la lógica fuerte de tres valores de Kleene, con dominio B3 = {T, F, U}.

El problema que resuelve es concreto: en la fase de planificación de Terraform, muchos atributos del proveedor cloud aparecen como `(known after apply)` y no están resueltos. Los clasificadores binarios tradicionales (seguro / inseguro) fuerzan una respuesta incorrecta en esos casos. Este adaptador separa explícitamente tres veredictos: T (Confirmed Reachable), F (Provably Isolated) y U (Epistemic Unknown), de modo que el verificador puede señalar incertidumbre epistémica en lugar de inventar una conclusión.

Es relevante por su enfoque neuro-simbólico aplicado a seguridad cloud y por su eficiencia: un adaptador de 30,53 MB sobre un modelo de 4B parámetros reporta, según la model card, resultados perfectos en un conjunto de verificación retenido (N = 48) frente a modelos de hasta 550B parámetros sin adaptar. La licencia es Apache 2.0, aunque el autor restringe el uso previsto a investigación académica no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (peft_type = LORA) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parámetros totales | 4B (modelo base); adaptador LoRA de 30,53 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM con `max_model_len=8192`); contexto nativo del modelo base no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5, no especificadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base Qwen/Qwen3.5-4B |

Configuración LoRA: r = 8, lora_alpha = 32, lora_dropout = 0.0.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros. La innovación no está en la arquitectura del modelo base sino en la formulación del problema: el adaptador se entrena mediante SFT (supervised fine-tuning) para emitir JSON estructurado con un veredicto en el dominio de Kleene B3 = {T, F, U}, junto con probabilidades por clase y una justificación breve. La salida esperada sigue el esquema `{"verdict": "T"|"F"|"U", "probs": {"T": float, "F": float, "U": float}, "rationale": "short"}`.

El entrenamiento se orienta a planes de Terraform multiproveedor con atributos no resueltos en tiempo de plan. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; esa información no está disponible. Sí se indica que la evaluación se realizó de forma determinista con `temperature=0.0` y `enable_thinking=False`, lo que sugiere que el adaptador está calibrado para producir JSON compacto sin cadena de pensamiento intermedia. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Verificación de alcanzabilidad en planes de Terraform bajo lógica de Kleene de tres valores (T, F, U).
- Clasificación de rutas de ataque desde fronteras externas (INTERNET / REDZONE) hasta activos protegidos.
- Emisión de JSON estructurado con veredicto, probabilidades por clase y justificación breve.
- Manejo explícito de incertidumbre epistémica: distingue entre "no hay ruta" (F) y "no se puede determinar" (U) cuando hay atributos sin resolver.
- Análisis de seguridad cloud multiproveedor a partir de planes de Terraform en JSON.
- Generación de texto (pipeline text-generation) heredada del modelo base Qwen3.5-4B.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Puerta de admisión en CI/CD: integrar el adaptador como paso de verificación previo al `apply` de Terraform, de modo que los planes con rutas confirmadas (T) se bloqueen y los inciertos (U) se escalen a revisión humana en lugar de aprobarse o rechazarse automáticamente.
- Triaje de hallazgos en auditoría cloud: clasificar automáticamente planes de Terraform multiproveedor y priorizar los casos T para revisión inmediata, dejando los U para análisis manual con acceso a los atributos resueltos.
- Investigación neuro-simbólica: usar el adaptador como componente neuronal en una arquitectura híbrida junto a un verificador formal determinista de alcanzabilidad, comparando la salida del modelo con la del verificador simbólico.
- Docencia en seguridad de la información: emplear el modelo como ejemplo práctico de lógica de tres valores aplicada a la verificación de configuraciones cloud en asignaturas de seguridad.
- Preprocesamiento de planes antes de un verificador formal: el adaptador puede filtrar y etiquetar planes para reducir el espacio de búsqueda del verificador determinista, que se reserva para los casos U.
- Evaluación comparativa de modelos: servir como referencia de un adaptador pequeño y especializado frente a modelos generalistas de mayor tamaño en tareas de clasificación estructurada con incertidumbre.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un conjunto de verificación retenido (N = 48), con `temperature=0.0` y `enable_thinking=False`:

| Modelo | Configuración | JSON válido | Exactitud | Macro-F1 | F1 clase U | Brier score (menor es mejor) |
|---|---|---:|---:|---:|---:|---:|
| Llama-3.1-8B-Instruct | 3-shot | 1.0000 | 0.4583 | 0.4700 | 0.7692 | 1.0138 |
| Qwen3.8-27B | 3-shot | 0.6458 | 0.6458 | 0.7844 | 0.7692 | 0.2396 |
| Qwen3.6-35B-A3B | 3-shot | 1.0000 | 0.7083 | 0.6807 | 0.4762 | 0.5362 |
| Nemotron-3-Ultra-550B-A55B | 3-shot | 0.8750 | 0.8125 | 0.8650 | 0.9333 | 0.2167 |
| omsu-infosec/IaC-Kleene-Verifier-4B-LoRA | 0-shot (SFT) | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0054 |

Los resultados son los publicados por el autor del modelo; no se dispone de verificación independiente en la información proporcionada. La muestra es pequeña (N = 48), lo que limita la interpretación estadística de las diferencias.

## Requisitos de hardware

- El adaptador LoRA ocupa 30,53 MB en safetensors; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en bfloat16 y alrededor de 2,5-3 GB en cuantización de 4 bits (estimación orientativa, no indicada en la model card).
- GPU recomendadas: A100 o H100 para servir con vLLM en producción; RTX 4090 o RTX 3090 suficientes para inferencia del modelo base en bfloat16.
- Cabe en GPU de consumo: sí, el modelo base de 4B en bfloat16 cabe en tarjetas con 8-12 GB de VRAM; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=16` (ejemplo oficial de la model card); transformers + peft (ejemplo oficial). No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IaC-Kleene-Verifier-4B-LoRA | 4B (base) + LoRA | 8192 (config. ejemplo) | Verificación IaC con lógica de Kleene, adaptador SFT | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales, 3B activos (MoE) | no disponible | Modelo generalista evaluado en 3-shot sobre la misma tarea | no disponible | Hugging Face |
| Nemotron-3-Ultra-550B-A55B | 550B totales, 55B activos (MoE) | no disponible | Modelo generalista de gran escala evaluado en 3-shot | no disponible | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | no disponible | Modelo generalista evaluado en 3-shot | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la tabla de benchmarks de la model card; no se dispone de datos de otros adaptadores especializados en verificación de IaC para comparar directamente.

## Limitaciones y advertencias

- El autor restringe el uso previsto a investigación académica y educativa no comercial, pese a que la licencia declarada es Apache 2.0; conviene revisar esta aparente contradicción antes de un uso comercial.
- Los benchmarks se basan en un conjunto retenido de solo 48 ejemplos, sin verificación independiente; los resultados perfectos deben interpretarse con cautela.
- El modelo solo soporta inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje: la salida puede ser plausible pero incorrecta, especialmente en planes de Terraform con estructuras complejas o proveedores poco representados en el entrenamiento.
- El autor recomienda explícitamente combinar la salida probabilística con un verificador formal determinista de alcanzabilidad en entornos de producción o en puertas de admisión de CI/CD críticas.
- Requiere el modelo base Qwen/Qwen3.5-4B y no funciona de forma autónoma; el adaptador por sí solo no es un modelo completo.
- No se documentan sesgos específicos, pero al derivar de un modelo base generalista puede heredar sesgos de este.
- La ventana de contexto de 8192 tokens en el ejemplo de despliegue puede ser insuficiente para planes de Terraform muy grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omsu-infosec/IaC-Kleene-Verifier-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- ORCID del autor: https://orcid.org/0000-0002-7348-9287
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentación de vLLM (soporte LoRA): https://docs.vllm.ai/
