# zhicao/FACT

## Resumen

FACT (Force–Action–Track) es un modelo fundacional de tipo VLA (vision-language-action) orientado a robótica diestra, desarrollado por el usuario zhicao y publicado en Hugging Face bajo licencia MIT. Su objetivo es mapear observaciones multimodales (imagen, texto y lecturas táctiles) a secuencias de acciones motoras de alta frecuencia, resolviendo el problema de la manipulación robótica fina que requiere coordinación entre percepción visual y control de fuerza. Es relevante porque combina una política de acción generativa con una etapa explícita de refinamiento táctil, un enfoque poco habitual en los VLA publicados hasta la fecha.

El modelo se distribuye en cuatro checkpoints: `fact_small` (213 M parámetros, transformer block-causal de 12 capas, d=1024), `fact_large` y `fact_large_human` (5,09 B y 5,12 B parámetros respectivamente, DiT estilo Wan de 30 capas, d=3072) y `trex_human` (4,19 B, política T-Rex basada en Qwen3-VL-2B MoT con VQ-VAE táctil). La política predice chunks de acción EEF62 de 16 pasos a 20 Hz junto con los 16 estados futuros, y después aplica un refinamiento solo de fuerza a partir de 10 sensores táctiles F6 refrescados a 5 Hz.

La arquitectura emplea percepción congelada (tokenizador de imagen VAE de Wan2.2 y codificador de texto umT5-XXL) que se ejecuta offline, de modo que el entrenamiento e inferencia de la política operan sobre latentes precalculados. El repositorio ocupa 29,8 GB e incluye pesos en fp32 (small) y bf16 con etapa de fuerza fp32 (large).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer block-causal (small) / DiT estilo Wan block-causal (large); T-Rex = Qwen3-VL-2B MoT + VQ-VAE táctil |
| Parametros totales | 213 M (fact_small); 5,09 B (fact_large); 5,12 B (fact_large_human); 4,19 B (trex_human) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 pasos de acción (chunk de 16 a 20 Hz); ventana de historial de fuerza de 16 pasos; texto de 64 tokens |
| Tipos de cuantizacion | no disponible (pesos fp32 y bf16 en el repo; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el codificador de texto umT5-XXL es multilingüe, pero la model card no declara idiomas) |
| Licencia | MIT (con excepción: `fact/perception/` y `fact/large/wan/` heredan la licencia de Wan2.2) |
| Formato de pesos | PyTorch `.pt` (`fact_model.pt`, `fact_large_model.pt`, `model.pt`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La política FACT se compone de un tronco transformer block-causal que recibe un contrato de batch común: `state` [B,K,64], `obs_latents` [B,K,48,10,20] (latentes de imagen del VAE de Wan2.2), `current_force` [B,K,10,6], `force_history` [B,K,16,10,6], `force_history_valid` [B,K,16], `text_tokens` [B,64,4096] y `text_mask` [B,64]. La salida es un chunk de 16 acciones delta-base normalizadas de 62 dimensiones (padding a 64), junto con los 16 estados futuros EEF62. La generación sigue un esquema de flujo grueso con τ de 1 a 0,4, seguido de una etapa de refinamiento solo de fuerza (τ de 0,4 a 0) que se refresca a 5 Hz a partir de 10 sensores táctiles F6 y puede reejecutarse en offsets 0/4/8/12 mediante `refine_action_suffix()`.

La variante `fact_large` usa un tronco DiT de 30 capas y d=3072 al estilo Wan, con atención fusionada FlashAttention/cuDNN cuando está disponible y fallback a SDPA de PyTorch. La percepción (VAE de Wan2.2-TI2V-5B y umT5-XXL) está congelada y se ejecuta offline. El checkpoint `trex_human` es una política T-Rex independiente (Qwen3-VL-2B MoT más VQ-VAE táctil) que se carga con el código de T-Rex, no con `fact/`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; `fact_large_human` y `trex_human` se describen como preentrenados solo con datos humanos.

## Capacidades

- Predicción de chunks de acción robótica de 16 pasos a 20 Hz en espacio delta-base EEF62 (62 dimensiones normalizadas).
- Predicción conjunta de estados futuros EEF62 (16 pasos), útil para planificación y consistencia temporal.
- Refinamiento táctil de fuerza a 5 Hz a partir de 10 sensores F6, con reejecución en offsets 0/4/8/12.
- Percepción visual mediante latentes del VAE de Wan2.2 (48 canales, 10×20 por paso).
- Condicionamiento por texto mediante tokens de umT5-XXL (64 tokens, 4096 dimensiones).
- Aprendizaje de destreza humano-a-robot (human-to-robot dexterity) según el título del modelo.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-step: no disponible en el sentido de agentes LLM; el bucle de refinamiento táctil es multi-paso a nivel de control.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: modo cascada (`mode="cascade"`) de muestreo, estadísticas de normalización para invertir delta-base a absoluto (`fact.runtime_stats.delta_base_to_absolute()`).

## Casos de uso

- Manipulación robótica de precisión con control de fuerza: el modelo predice acciones y las refina con lecturas táctiles a 5 Hz, adecuado para tareas como inserción de conectores o ensamblaje donde la fuerza importa tanto como la posición.
- Teleoperación humano-a-robot: al estar entrenado con datos humanos (`fact_large_human`, `trex_human`), puede transferir destrezas demostradas por operadores a políticas autónomas.
- Control de robots diestros con múltiples dedos: los 10 sensores F6 y el estado EEF62 permiten coordinar manos con varios puntos de contacto.
- Investigación en VLA táctil: la separación entre etapa gruesa (flujo τ 1→0,4) y refinamiento de fuerza (τ 0,4→0) facilita ablaciones y estudios de contribución de la modalidad táctil.
- Generación de trayectorias con planificación a corto plazo: la predicción de 16 estados futuros permite anticipar la evolución de la pinza y detectar inconsistencias antes de ejecutar.
- Prototipado en laboratorio con `fact_small` (213 M): su tamaño reducido permite iterar en una sola GPU consumer para validar pipelines de datos y contratos de batch antes de escalar a `fact_large`.
- Integración en bucles de control a 20 Hz: el chunk de 16 pasos a 20 Hz cubre 0,8 s de horizonte, compatible con controladores de tiempo real que refrescan a 5 Hz la etapa de fuerza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `fact_small` en fp32 (213 M) requiere aproximadamente 1 GB de pesos más activaciones; `fact_large` en bf16 (5,09 B) requiere unos 10-11 GB solo para pesos, más la etapa de fuerza en fp32 y los latentes de percepción.
- La percepción congelada (VAE de Wan2.2-TI2V-5B y umT5-XXL) se ejecuta offline; si se ejecuta en línea añade varios GB de VRAM no cuantificados en la model card.
- GPU recomendadas: A100 o H100 para `fact_large` en producción; RTX 4090 (24 GB) es viable para `fact_large` en bf16 si la percepción se precalcula.
- Cabe en GPU consumer: `fact_small` en cualquier GPU con 4 GB o más; `fact_large` en RTX 4090/3090 con percepción offline.
- Opciones de despliegue: el paquete `fact/` con PyTorch >= 2.8, diffusers, einops y transformers; FlashAttention o cuDNN fused attention opcionales con fallback a SDPA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles; la model card solo indica frecuencia de acción de 20 Hz y refresco táctil de 5 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FACT (fact_large) | 5,09 B | 16 pasos a 20 Hz + 16 estados | Visión, texto, fuerza táctil | MIT (percepción con licencia Wan2.2) | Hugging Face, repo 29,8 GB |
| FACT (fact_small) | 213 M | 16 pasos a 20 Hz + 16 estados | Visión, texto, fuerza táctil | MIT | Hugging Face |
| T-Rex (trex_human) | 4,19 B | no disponible | Visión, texto, táctil (VQ-VAE) | MIT | Hugging Face, código en GitHub |
| Alternativas VLA generales (p. ej. RT-2, OpenVLA) | no disponible en la información | no disponible | Visión, texto, acción | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento con estas alternativas; la comparativa se limita a parámetros, modalidades y licencia.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks ni evaluaciones cuantitativas; el rendimiento real en tareas de manipulación es desconocido.
- La model card no documenta sesgos, composición del dataset ni procedencia de los datos humanos, lo que impide evaluar sesgos de dominio o de demografía del operador.
- Riesgo de alucinación en el sentido de predicciones de acción inconsistentes: el modelo genera acciones y estados futuros de forma generativa, sin garantía de factibilidad física.
- El contrato de batch es estricto (dimensiones fijas de 64, 48×10×20, 10×6, 16×10×6); desviarse de él requiere adaptación de código.
- La licencia MIT no cubre `fact/perception/` ni `fact/large/wan/`, que heredan la licencia de Wan2.2; es necesario revisarla para uso comercial.
- `trex_human` requiere el código de T-Rex, no el paquete `fact/`; mezclar ambos es un error frecuente.
- El repositorio de 29,8 GB y la dependencia de pesos de percepción externos (Wan2.2-TI2V-5B) complican el despliegue en entornos con poco almacenamiento.
- No hay soporte documentado de cuantización (GGUF, AWQ, GPTQ) ni de servidores de inferencia estándar, lo que limita el despliegue en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhicao/FACT
- Código de T-Rex (para `checkpoints/trex_human`): https://github.com/ZhuoyangLiu2005/T-Rex
- Pesos de percepción Wan2.2-TI2V-5B: referenciados en la model card como `checkpoints/Wan2.2-TI2V-5B/` (VAE, umT5-XXL); no se proporciona URL directa en la información disponible.
- Documentación interna del repo: `docs/METHOD.md` (fact_small / fact_base) y `docs/FACT_LARGE.md` (fact_large).
