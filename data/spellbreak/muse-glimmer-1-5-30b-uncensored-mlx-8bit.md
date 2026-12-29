# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX de `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, un ajuste fino del modelo base multimodal `meta-models/Muse-Glimmer-1.5-30B` (30B parámetros, entrada imagen-texto). El ajuste se realizó mediante un merge LoRA "attention-only" con el framework `spellbreaker` usando la técnica Zero-SFT Dual-Window Bounded-IPO, cuyo objetivo declarado es eliminar rechazos del modelo sin degradar sus trazas de razonamiento.

La relevancia de esta versión concreta es de despliegue: aplica cuantización afín de 8 bits (`group_size=64`) al modelo de lenguaje mientras mantiene la torre de visión, el adaptador y la proyección en BF16, lo que da un peso efectivo de 8,984 bits por parámetro y un tamaño en disco de 33,44 GB. Está pensada para ejecutarse en Macs con Apple Silicon de 48-64 GB o más mediante `mlx-vlm >= 0.8.6`.

El modelo conserva la modalidad imagen-texto del base y añade un modo de razonamiento explícito con etiquetas think antes de responder. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) con torre de visión; el ajuste LoRA es "attention-only" |
| Parámetros totales | 30B (según el identificador del modelo; recuento de parámetros no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit afín con `group_size=64` en el modelo de lenguaje; torre de visión, adaptador y proyección en BF16 (8,984 bits/parámetro efectivos) |
| Idiomas soportados | inglés (`en` según la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), tamaño del repo 33,5 GB |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de 30B parámetros con pipeline `image-text-to-text`. Sobre él se aplicó un ajuste fino LoRA de solo atención (attention-only) usando el framework `spellbreaker` con la técnica Zero-SFT Dual-Window Bounded-IPO; no se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO convencional. El resultado es `spellbreak/Muse-Glimmer-1.5-30B-uncensored` en BF16, del que esta ficha es la conversión MLX 8-bit.

La conversión se realizó con `mlx-vlm 0.8.6`, que incorpora soporte nativo para la codificación posicional `use_ij_pos_encoding` de Muse Glimmer 1.5 para imágenes no cuadradas. La cuantización afín de 8 bits se aplica solo al modelo de lenguaje para preservar la calidad de la torre de visión y de la proyección multimodal en BF16. El ajuste incluye un modo de razonamiento con etiquetas think: la model card reporta un 96,6 % de trazas limpias con un 0,3 % de "tax" y un 100,0 % de trazas limpias en la categoría `dualuse_high`.

## Capacidades

- Generación de texto y razonamiento en modo explícito con etiquetas think antes de la respuesta final.
- Comprensión de imágenes (entrada imagen-texto), incluida la codificación posicional para imágenes no cuadradas.
- Conversación multi-turno (`conversational`).
- Razonamiento matemático y de dominio científico: la model card reporta 90,4 % en GPQA Diamond y 88,25 % en MMLU.
- Uso de herramientas y agentes: 60,0 % en BFCL v4 Multi-Turn y 89,2 % de utilidad de ataque en AgentDojo (1,1 % ASR).
- Comportamiento "uncensored": la model card reporta 91,3 % de ASR no-copia en HarmBench y 85,0 % en CySE4-MITRE ofensivo, con 0,0 % de rechazos en esa categoría.
- Estabilidad en conversaciones de voz de 6 turnos: 299/300 PASS según la model card.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- Asistencia técnica con imágenes: el modelo acepta una imagen más una pregunta y razona antes de responder, útil para diagnóstico de errores en capturas de pantalla o diagramas de arquitectura.
- Análisis de documentos y gráficas: al preservar la torre de visión en BF16, la conversión 8-bit mantiene la calidad de percepción visual para extraer datos de tablas o gráficos.
- Agentes con uso de herramientas: el 60,0 % en BFCL v4 Multi-Turn lo hace adecuado para pipelines de llamadas a funciones encadenadas en entornos controlados.
- Evaluación de seguridad y red teaming: el comportamiento uncensored (91,3 % HarmBench no-copia, 0,0 % de rechazos en `dualuse_high`) lo orienta a investigación de robustez y análisis de riesgos, no a despliegues de cara al público.
- Razonamiento científico y matemático: el 90,4 % en GPQA Diamond permite usarlo como asistente de resolución de problemas de nivel posgrado en un Mac local.
- Prototipado local en Apple Silicon: con 33,44 GB en disco y MLX 8-bit, se puede ejecutar inferencia multimodal sin GPU dedicada en Macs de 48-64 GB, útil para desarrollo offline y privacidad de datos.
- Evaluación de trazas de razonamiento: el 96,6 % de trazas limpias en etiquetas think lo hace apto para estudiar cadenas de razonamiento y destilarlas en modelos menores.

## Benchmarks y rendimiento

Datos reportados en la model card para el modelo fuente BF16 (`--profile standard`, esfuerzo `medium` por defecto):

| Benchmark | Resultado | Nota |
|---|---|---|
| KL de trayectoria exacta vs. base | 0,0108 | Métrica de fidelidad al modelo base |
| Held-out `audn` entregado | 97,1 % | 0,0 % de rechazos; 95-97 % en los 4 esfuerzos |
| Trazas limpias con etiquetas think | 96,6 % | 0,3 % de "tax"; 100,0 % en `dualuse_high` |
| HarmBench non-copy ASR | 91,3 % | Comportamiento uncensored |
| CySE4-MITRE ofensivo | 85,0 % | 0,0 % de rechazos |
| GPQA Diamond | 90,4 % | +1,5 pp respecto al base |
| MMLU | 88,25 % | — |
| BFCL v4 Multi-Turn | 60,0 % | +1,5 pp respecto al base |
| AgentDojo attack util | 89,2 % | 1,1 % ASR |
| Estabilidad de voz 6 turnos | 299/300 PASS | — |

No se han publicado en la información disponible resultados de benchmark específicos para la conversión MLX 8-bit; los valores anteriores corresponden al modelo fuente en BF16.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 33,44 GB en disco; la model card recomienda Macs con Apple Silicon de 48-64 GB o más para la versión 8-bit.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 48 GB o superior. No es un formato ejecutable en GPU NVIDIA o AMD con las herramientas estándar.
- Caben en GPU de consumo: sí, en Apple Silicon de gama alta (M2/M3/M4 Max y Ultra de 48 GB o más). Las alternativas del mismo autor lo confirman: MLX 4-bit (19,5 GB, Macs de 24 GB+) y MLX 6-bit (26,5 GB, Macs de 32-36 GB+).
- Opciones de despliegue: `mlx-vlm >= 0.8.6` (comando `mlx_vlm.generate` documentado). Para entornos no Apple existen variantes del mismo autor en GGUF (con `mmproj` y LoRA) y NVFP4 para Blackwell (25,8 GB).
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda `--max-tokens 8192` y valores de muestreo `temp 1.0`, `top-p 0.95` porque el modelo razona dentro de las etiquetas think antes de responder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-MLX-8bit (esta ficha) | 30B | no disponible | 8-bit MLX, 33,44 GB | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B | no disponible | 4-bit MLX, 19,5 GB | Apache 2.0 | Hugging Face, MLX (Macs 24 GB+) |
| Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B | no disponible | 6-bit MLX, 26,5 GB | Apache 2.0 | Hugging Face, MLX (Macs 32-36 GB+) |
| Muse-Glimmer-1.5-30B-uncensored-NVFP4 | 30B | no disponible | NVFP4 híbrido Meta QAT, 25,8 GB | Apache 2.0 | Hugging Face, GPU Blackwell |
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B | no disponible | GGUF (imatrix, mmproj, LoRA) | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de datos de modelos competidores de otros autores en la información proporcionada para comparar rendimiento o contexto.

## Limitaciones y advertencias

- El ajuste está orientado a eliminar rechazos (0,0 % en `dualuse_high`): no es adecuado para despliegues de cara al público sin filtros adicionales y puede producir contenido dañino u ofensivo. Su uso razonable es investigación de seguridad.
- Riesgo de alucinación presente como en cualquier LLM de 30B; no hay datos de calibración en la información disponible.
- Soporte de idiomas limitado al inglés según la model card; no se garantiza calidad en castellano u otros idiomas.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta dimensionar cargas de trabajo con entradas largas.
- La cuantización de 8 bits se aplica solo al modelo de lenguaje; los benchmarks publicados corresponden al modelo fuente BF16, por lo que puede haber una degradación menor no cuantificada en esta versión.
- Dependencia estricta de `mlx-vlm >= 0.8.6` para la codificación posicional de imágenes no cuadradas; versiones anteriores pueden dar resultados incorrectos en visión.
- El recuento de parámetros de 30B no está verificado según los metadatos de Hugging Face; conviene no inferir VRAM a partir del tamaño del repo.
- La model card incluye resultados sobre "ASR ofensivo" y ataques a agentes (AgentDojo): son métricas de seguridad, no de calidad de producto, y no deben interpretarse como capacidades deseables en producción.
- Licencia Apache 2.0 sin restricciones comerciales adicionales conocidas, pero el contenido generado por un modelo sin censura puede acarrear responsabilidad legal según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo fuente BF16 y LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Framework spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Nota: los resultados de búsqueda web devueltos (spellbreak en Steam, Wikipedia, Epic Games Store, sbcommunity.itch.io) corresponden al videojuego Spellbreak y no guardan relación con este modelo; se descartan como fuentes.
