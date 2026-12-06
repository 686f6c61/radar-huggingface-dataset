# SZLHOLDINGS/a11oy-r2

## Resumen

a11oy-r2, publicado bajo el nombre de visualización Llamk'aq r2, es un adaptador LoRA desarrollado por SZL Holdings sobre el modelo base Qwen3.5-0.8B de Qwen (distribuido por unsloth). No se trata de un modelo completo, sino de un ajuste fino PEFT de rango 8 que se carga encima del modelo base para modificar su comportamiento en un dominio vertical concreto, definido por el autor como "estate-vertical" y con una filosofía de decisión "fail-closed" (ante la duda, el modelo retiene o bloquea en lugar de ejecutar).

El adaptador se entrenó con QLoRA sobre un conjunto de datos propio (SZLHOLDINGS/szl-1-doctrine-sft, 81 filas, 120 pasos, pérdida de entrenamiento de 0,9912) y está pensado como un "órgano de decisión gobernada": según la model card, puede retener (HOLD) y bloquear (BLOCK) acciones, pero no ejecutarlas. Esto lo sitúa en la categoría de adaptadores de alineación y control para agentes, más que en la de modelos de propósito general.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores pequeños y baratos que imponen políticas de seguridad o gobernanza sobre modelos base ligeros, con trazabilidad explícita mediante recibos de entrenamiento auditables (schema szl.training_receipt.v2). Con 0,8B de parámetros en el base y un adaptador de rango 8, el coste de despliegue es mínimo, aunque su alcance funcional es muy restringido y su evaluación pública es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B) + adaptador LoRA rsLoRA |
| Parametros totales | 0,8B en el modelo base; adaptador LoRA de rango 8 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-0.8B; no especificada en la información) |
| Tipos de cuantizacion | QLoRA durante entrenamiento; el adaptador se distribuye en safetensors; cuantizaciones del base no especificadas |
| Idiomas soportados | No disponible (la model card no declara idiomas; hereda los del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador aplica rsLoRA (rank-stabilized LoRA) de rango 8 y alpha 16 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17). Se entrenó con QLoRA usando la librería unsloth, con semilla 20260721, sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (revisión 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) combinado con turnos verticales gobernados y filas muestreadas de a11oy-code-sft-v1. El entrenamiento constó de 120 pasos sobre 81 filas, con una pérdida final registrada de 0,9912.

La innovación técnica destacable no está en la arquitectura (que es un LoRA estándar sobre un transformer convencional) sino en el aparato de trazabilidad: el repositorio incluye recibos de entrenamiento en formato JSON con esquema versionado (szl.training_receipt.v2), estado MEASURED y hashes sha256, además de una auditoría de recibos que verifica las afirmaciones de la model card. No se documentan fases de RLHF ni DPO; el ajuste es SFT supervisado.

## Capacidades

- Generación de texto conversacional en el dominio vertical definido por el autor ("estate-vertical").
- Decisión gobernada: puede emitir veredictos de retención (HOLD) y bloqueo (BLOCK) sobre acciones propuestas, según la descripción del autor.
- Alineación con una doctrina propia (szl-1-doctrine) inyectada mediante SFT.
- Capacidades heredadas del base Qwen3.5-0.8B (generación de texto general, razonamiento básico), aunque el adaptador puede degradarlas al estar especializado.
- Soporte de tool calling: no documentado explícitamente; no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a decisiones de una sola etapa (HOLD/BLOCK), no a ejecución.
- Capacidades multilingües: no declaradas; dependen del base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Puerta de decisión en pipelines de agentes: el adaptador puede colocarse como capa de control que recibe una acción propuesta y emite HOLD o BLOCK antes de que un agente la ejecute, aprovechando su entrenamiento específico en doctrina de retención.
- Filtrado de acciones en sistemas de automatización con requisitos de cumplimiento: al ser "fail-closed", sirve como salvaguarda por defecto en flujos donde la ejecución no autorizada es costosa.
- Prototipado rápido de políticas de gobernanza: con 0,8B de base y un adaptador de rango 8, se puede desplegar en una sola GPU de consumo para experimentar con reglas de decisión antes de escalar a modelos mayores.
- Investigación sobre alineación y control: útil como caso de estudio de adaptadores SFT que imponen doctrinas explícitas con recibos auditables, replicable con presupuesto mínimo.
- Evaluación de trazabilidad de modelos: el repositorio sirve de ejemplo de model card con auditoría de recibos (claim check VERIFIED), útil para quienes diseñan procesos de documentación de modelos.
- Demostraciones educativas de LoRA y QLoRA: el adaptador y sus ficheros de configuración permiten ilustrar el flujo completo de carga con transformers + peft en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente una evaluación de humo (smoke-eval-r1.json) con salidas medidas pero sin puntuaciones declaradas ("no scores claimed"), y el autor indica explícitamente que el entrenamiento no constituye aprobación de despliegue y que el despliegue está condicionado a una evaluación sustantiva pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en fp16 requiere aproximadamente 1,6 GB de pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits cabría en torno a 0,5-0,7 GB. El adaptador LoRA añade una cantidad marginal (rango 8 sobre 7 proyecciones).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes. También es viable en CPU para pruebas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño del base, se espera baja latencia en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a11oy-r2 (este) | 0,8B base + LoRA r8 | No disponible | Adaptador PEFT vertical | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo completo | Apache 2.0 (según base) | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen pequeños | ~0,8B base | Heredado | Adaptador PEFT | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para a11oy-r2 frente a alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Cualquier comparación de calidad quedaría sin respaldo empírico.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está desplegado y que el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva; la finalización del entrenamiento no equivale a aprobación.
- No hay benchmarks públicos ni evaluación de calidad más allá de un smoke eval sin puntuaciones; el rendimiento real es desconocido.
- El entrenamiento se realizó sobre solo 81 filas y 120 pasos, lo que limita severamente la generalización y aumenta el riesgo de sobreajuste a la doctrina del dataset.
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño y especializado, la fiabilidad fuera de su dominio es dudosa.
- Sesgos conocidos: no documentados; el adaptador impone una doctrina concreta ("fail-closed") que puede no ser apropiada para todos los contextos y que privilegia la retención sobre la acción.
- Idiomas soportados no declarados; el comportamiento multilingüe depende del base y no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la model card advierte que los enlaces de tarjeta son metadatos de descubrimiento, no atestación del productor (producer_verified no reclamado).
- El repositorio tiene 0,0 GB de tamaño reportado y muy pocas descargas (101) y likes (0), lo que indica escasa validación por parte de la comunidad.
- El nombre de visualización (Llamk'aq r2) es solo de exhibición y no altera el identificador del repositorio; puede generar confusión.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-r2/blob/7102e82171213ab98f55fe428bf26bd5fb148a1c/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/a11oy-r2/blob/7102e82171213ab98f55fe428bf26bd5fb148a1c/evaluations/smoke-eval-r1.json
- Repositorio GitHub (cableado canónico): https://github.com/szl-holdings/a11oy
- Registro de activos SZL: https://github.com/szl-holdings/szl-asset-registry
