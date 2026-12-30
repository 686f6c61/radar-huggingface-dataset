# vnaemann/guardrail_prmn

## Resumen

`vnaemann/guardrail_prmn` es un repositorio de artefactos de ejecución para `dgate`, una pasarela de guardarraíles (guardrail) y privacidad con filosofía fail-closed, desarrollada por el usuario vnaemann. No es un modelo único, sino un paquete de cuatro componentes que trabajan en conjunto: un detector de entidades PII basado en GLiNER exportado a ONNX, una cabecera de prompt basada en ModernBERT (`Mobert8`), un adaptador LoRA sobre Qwen3.5-0.8B y un conjunto de datos sintéticos para entrenamiento y validación.

El objetivo es filtrar y enmascarar información personal identificable (PII) en el tráfico hacia y desde modelos de lenguaje, además de aplicar reglas de guardarraíl a nivel de prompt. La propuesta es relevante porque combina detección de spans PII clásica con un pequeño modelo de lenguaje (SLM) ajustado y una cabecera de estimación de riesgo, todo empaquetado para inferencia local con cuantización ONNX y licencias permisivas en sus componentes derivados.

Conviene señalar que el repositorio no distribuye los pesos base de Qwen3.5-0.8B; el adaptador LoRA debe aplicarse sobre una copia del modelo base obtenida por separado. El tamaño del repositorio es de 1,1 GB y la librería de carga declarada es `dgate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: GLiNER exportado a ONNX (detector de spans), ModernBERT-base con cabeceras de prompt (Mobert8) y adaptador LoRA sobre Qwen3.5-0.8B |
| Parametros totales | No disponible (depende del componente: ModernBERT-base ~149 M en la cabecera, Qwen3.5-0.8B en el SLM, GLiNER variable) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportación ONNX cuantizada para GLiNER; el resto no disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` (GLiNER derivado de `urchade/gliner_multi_pii-v1` Apache-2.0; Mobert8 derivado de `answerdotai/ModernBERT-base` Apache-2.0; datos sintéticos CC-BY-4.0; Qwen3.5-0.8B con su propia licencia) |
| Formato de pesos | ONNX (`gliner/model.onnx`, `mobert8/onnx/`), safetensors (`slm-lora/adapter_model.safetensors`), PyTorch (`mobert8/best/model.pt`) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro piezas complementarias. `gliner/` contiene un detector de spans PII derivado de `urchade/gliner_multi_pii-v1`, exportado y cuantizado a ONNX para ejecución en runtime. `mobert8/` redefine una cabecera de prompt sobre `ModernBERT-base`, con encoders exportados a ONNX y solo las cabeceras entrenadas guardadas en `best/model.pt`. `slm-lora/` es un adaptador LoRA sobre Qwen3.5-0.8B, con plantilla de chat y configuración, destinado a aplicar reglas o matices sobre el texto gestionado por la pasarela.

Los datos de entrenamiento del adaptador SLM provienen de `open-data/slm/`, un conjunto de ventanas de entrenamiento y validación sintéticas generadas de forma controlada (solo valores fabricados), publicadas bajo licencia CC-BY-4.0, con `manifest.json` y un script `verify.py` de verificación. No se publican datos sobre volumen de tokens, composición del dataset ni si se aplicó RLHF o DPO. La arquitectura combinada es heterogénea: el runtime `dgate` ejecuta GLiNER ONNX y Mobert8 ONNX para capas rápidas de detección y señalización, y delega tareas de razonamiento o de mayor matiz al adaptador sobre el SLM.

## Capacidades

- Detección de entidades PII (spans) en texto mediante GLiNER ONNX, con etiquetado basado en prompts de tipo.
- Señalización de riesgo a nivel de prompt mediante la cabecera Mobert8 (prompt-head gate).
- Aplicación de reglas de guardarraíl con comportamiento fail-closed: si falta un artefacto, la pasarela no sustituye silenciosamente otro modelo o tokenizador.
- Generación de texto y refinamiento contextual mediante el adaptador LoRA sobre Qwen3.5-0.8B.
- Modo solo reglas (`rules-only`) que funciona sin descargar ninguno de los artefactos.
- Salida estructurada en JSON mediante `dgate --text "..." --json`.

## Casos de uso

- Filtrado de PII en una pasarela LLM corporativa: `dgate` intercepta peticiones, detecta spans PII con GLiNER ONNX y los enmascara antes de reenviar la consulta al modelo final.
- Cumplimiento de RGPD en flujos de atención al cliente: el detector GLiNER marca nombres, correos, teléfonos y documentos para sustituirlos por tokens antes de almacenar logs.
- Pre-filtrado de prompts en aplicaciones de soporte con LLM: la cabecera Mobert8 asigna una señal de riesgo por prompt y permite abortar o redirigir consultas sospechosas antes del coste de inferencia del modelo grande.
- Clasificación y redacción en pipelines de datos: el adaptador LoRA sobre Qwen3.5-0.8B aplica matices de guardarraíl sobre fragmentos que han pasado el detector GLiNER.
- Evaluación local y reproducible de guardarraíles en CI: el script `verify.py` y el manifiesto de `open-data/slm/` permiten validar el comportamiento del SLM antes de promocionar una versión.
- Investigación sobre modelos pequeños para seguridad de contenido: el repositorio permite comparar el coste de aplicar cabeceras de prompt y un SLM pequeño frente a un LLM completo para la misma tarea.
- Uso como base para entrenar un guardarraíl propio: las ventanas sintéticas CC-BY-4.0 permiten reproducir el entrenamiento del adaptador LoRA sobre otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,1 GB; el adaptador LoRA y los artefactos ONNX caben en GPU de gama media. La inferencia con Qwen3.5-0.8B en precisión completa ronda 1,6-2 GB de VRAM, y con cuantización de 4 bits baja a menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para entornos de servidor, A100 o H100 no son necesarias, pero funcionan.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 o superiores con cuantización; el modo solo reglas funciona en CPU.
- Opciones de despliegue: runtime propio `dgate` (Python) con ONNX Runtime y safetensors; llama.cpp o vLLM no están documentados para este paquete en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vnaemann/guardrail_prmn` (GLiNER + Mobert8 + LoRA) | Híbrido, no disponible | No disponible | No disponible | `other` (componentes Apache-2.0 y CC-BY-4.0) | Hugging Face |
| `urchade/gliner_multi_pii-v1` | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` | ~149 M | 8 K | No disponible | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` | 0,8 B | No disponible | No disponible | Propia del modelo base | Hugging Face |

La comparación con los modelos fuente es directa en el caso de GLiNER y ModernBERT: `guardrail_prmn` es una reempaquetado con cabeceras entrenadas y adaptador LoRA añadidos. Frente a soluciones de guardarraíl más grandes (por ejemplo, clasificadores de PII basados en LLM), el enfoque de este repositorio prima el coste reducido y la ejecución local sobre el rendimiento absoluto; no hay datos publicados para cuantificar la diferencia.

## Limitaciones y advertencias

- El repositorio no incluye los pesos base de Qwen3.5-0.8B; el adaptador LoRA solo funciona si se obtiene ese modelo por otra vía y bajo su licencia.
- La licencia global es `other`, no permisiva: hay que revisar las licencias de cada componente (Apache-2.0, CC-BY-4.0 y la del modelo base) antes de uso comercial.
- Los datos sintéticos solo contienen valores fabricados; el adaptador puede no generalizar a distribuciones reales de PII.
- No se publican evaluaciones de rendimiento ni de falsos positivos/negativos en detección PII.
- El comportamiento fail-closed implica que la ausencia de cualquier artefacto bloquea la ejecución; en entornos con artefactos parciales esto puede traducirse en denegación de servicio si no se gestiona.
- El modelo es muy reciente (creado el 2026-12-29) y tiene cero descargas y cero likes, por lo que no hay evidencia comunitaria de robustez en producción.
- No se especifican idiomas soportados; GLiNER multi-PII suele cubrir varios idiomas, pero el resto de componentes no lo documenta.

## Enlaces

- Hugging Face: https://huggingface.co/vnaemann/guardrail_prmn
- Repositorio `dgate`: https://github.com/vnaeumann/guardrail_prmn (referenciado en la model card)
- Modelo base del detector GLiNER: https://huggingface.co/urchade/gliner_multi_pii-v1
- Modelo base de la cabecera de prompt: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo base del adaptador LoRA: https://huggingface.co/Qwen/Qwen3.5-0.8B
