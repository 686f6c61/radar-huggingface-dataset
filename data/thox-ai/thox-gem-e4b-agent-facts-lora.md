# Thox-ai/thox-gem-e4b-agent-facts-lora

## Resumen

`thox-gem-e4b-agent-facts-lora` es un adaptador LoRA (PEFT) publicado por Thox-ai sobre el modelo base `google/gemma-4-E4B-it`. No es un modelo independiente, sino un ajuste fino supervisado (SFT) orientado a "hechos de agente" (agent facts) del stack Gem-E4B de THOX, con rango r=16 y alpha=32. El repositorio ocupa 0,6 GB y contiene pesos en safetensors compatibles con la librería `peft`.

El adaptador esta etiquetado internamente como `not-for-release` y la propia model card indica que falla los controles de factualidad de la empresa (THOX factuality gates): sobre 12 prompts del suite de producto obtiene una puntuacion media de 1,391 frente a un umbral de 3,0, y sobre 13 prompts del suite de empresa obtiene 0,769 frente al mismo umbral. Aunque el repositorio es publico en Hugging Face desde el 23 de diciembre de 2026, el autor mantiene la recomendacion de no publicarlo ni promocionarlo en produccion.

Su relevancia es limitada y fundamentalmente documental: sirve como ejemplo de adaptador LoRA de bajo rango sobre Gemma 4 y como registro de un fallo de evaluacion de factualidad. No debe considerarse una version lista para uso comercial ni para despliegue en agentes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only; rango r=16, alpha=32 |
| Parametros totales | No disponible (adaptador de ~0,6 GB; parametros del base Gemma-4-E4B no detallados en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en formato compatible con transformers |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 sobre `google/gemma-4-E4B-it`, un modelo base de Google con arquitectura transformer decoder-only de la familia Gemma 4. El entrenamiento declarado es SFT (supervised fine-tuning) centrado en "agent facts" del stack THOX Gem-E4B, es decir, en inyectar o reforzar conocimiento factual especifico de agente. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La innovacion tecnica declarada se limita al propio esquema de evaluacion: dos controles de factualidad medidos (`thox_factuality_gate.json` y `thox_gate_company.json`) que registran por prompt respuestas, puntuaciones y veredicto. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni hibridos SSM.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base `gemma-4-E4B-it`.
- Ajuste especifico para "agent facts" segun la model card, aunque sin evidencia de exito en los controles de factualidad.
- Capacidad de cargarse como adaptador PEFT junto al base via `PeftModel.from_pretrained`.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- **Evaluacion de adaptadores LoRA en investigacion**: sirve como caso de estudio reproducible de un adaptador r=16 sobre Gemma 4 que no supera los umbrales de factualidad; util para calibrar pipelines de evaluacion internos.
- **Pruebas de carga y compatibilidad PEFT**: permite validar la cadena `transformers` + `peft` con un adaptador pequeno (0,6 GB) antes de integrar adaptadores mayores en un pipeline de despliegue.
- **Regresion de gates de factualidad**: los ficheros `thox_factuality_gate.json` y `thox_gate_company.json` pueden reutilizarse como plantilla de suite de evaluacion por prompt para medir factualidad en otros adaptadores.
- **Prototipado interno de "agent facts"**: en entornos de laboratorio de THOX, para experimentar con inyeccion de hechos de empresa; no apto para Produccion mientras no se superen los umbrales de 3,0.
- **Base para reentrenamiento del adaptador**: el configurado r=16/alpha=32 sirve de punto de partida para ajustes con mayor volumen de datos de hechos corporativos.
- **Auditoria de cumplimiento de licencia**: util para verificar flujos que heredan la licencia Gemma desde el base y documentar restricciones de distribucion.

## Benchmarks y rendimiento

| Gate file | Suite | Prompts | Puntuacion media | Umbral | Respuestas fabricadas | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 1,391 | 3,0 | 0 | FAIL |
| `thox_gate_company.json` | company | 13 | 0,769 | 3,0 | 0 | FAIL |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el adaptador pesa ~0,6 GB en disco, pero requiere cargar el modelo base `gemma-4-E4B-it` completo en memoria (no se dan cifras de VRAM para ese base en la informacion proporcionada).
- **GPU recomendadas**: no disponibles en la informacion proporcionada.
- **Consumo en GPU de consumo**: no disponible; depende del modelo base, cuyos requisitos no se especifican aqui.
- **Opciones de despliegue**: carga via `transformers` y `peft` (ejemplo incluido en la model card con `AutoModelForCausalLM.from_pretrained(..., device_map="auto")` y `PeftModel.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de "agent facts" sobre Gemma 4) con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- **Falla de factualidad**: el adaptador suspende los dos controles propios del autor (medias 1,391 y 0,769 frente a umbral 3,0), lo que indica riesgo alto de respuestas incorrectas en consultas sobre producto y empresa.
- **Estado not-for-release**: la model card pide explicitamente no publicar ni promocionar; esta desaconsejado su uso en produccion.
- **Licencia Gemma**: hereda las restricciones de la licencia Gemma del modelo base; el uso comercial esta sujeto a los terminos de esa licencia, no a permisividad Apache o MIT.
- **Idioma**: solo ingles declarado; no se garantiza comportamiento en castellano ni en otros idiomas.
- **Tamano del modelo base**: el adaptador depende de `google/gemma-4-E4B-it`; cualquier restriccion de acceso o cambio de version del base afecta al adaptador.
- **Repositorio publico pese al aviso interno**: el repositorio se publico el 23 de diciembre de 2026; la visibilidad publica no implica autorizacion de uso mas alla de la licencia Gemma.
- **Riesgo de alucinacion**: no se ha podido verificar la ausencia de respuestas fabricadas en evaluaciones externas; el autor reporta 0 respuestas fabricadas en los dos gates, pero la puntuacion media muy inferior al umbral sugiere errores factuales no catalogados como fabricacion.
- **Despliegue**: no hay documentada compatibilidad con runtimes de inferencia optimizados (vLLM, TGI, llama.cpp) ni cuantizacion, lo que limita su uso fuera de `transformers`+`peft`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-agent-facts-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentacion del autor: https://thox.ai/docs
