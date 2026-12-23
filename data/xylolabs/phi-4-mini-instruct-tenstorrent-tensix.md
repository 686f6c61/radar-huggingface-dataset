# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix es una redistribución cuantizada del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y orientada específicamente al hardware de aceleración de IA de Tenstorrent (arquitectura Tensix). El repositorio no contiene un modelo nuevo entrenado desde cero, sino los pesos del Phi-4-mini original convertidos a formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) y empaquetados como tiles nativos de Tensix, listos para ejecutarse con el runtime `tensix-runner` sobre chips Blackhole (TT-QuietBox 2).

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: la cuantización específica para aceleradores no convencionales (no NVIDIA/AMD), con métricas de fidelidad numérica (KL frente a BF16) y de rendimiento energético publicadas junto a los pesos. El paquete ocupa 4,7 GB y reduce el modelo a una mezcla de precisión: capas MLP en `bfloat4_b`, atención en `bfloat8_b` y el resto de tensores en BF16.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc., licenciado bajo MIT y con soporte declarado únicamente para inglés en la model card (aunque la medición de KL menciona posiciones en inglés y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Phi-4-mini-instruct de Microsoft), cuantizado para tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (heredados de Phi-4-mini-instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion), BF16 (resto de tensores); empaquetado en tiles Tensix |
| Idiomas soportados | Ingles (declarado en la model card); la evaluacion KL cubre posiciones en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`) |
| Tamano del repositorio | 4,7 GB (4,689 GB empaquetado) |
| Modelo base | microsoft/Phi-4-mini-instruct |
| Runtime requerido | tensix-runner v0.2.0 o superior; tt-metal / ttnn 0.83.0 |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-mini-instruct de Microsoft, un transformer de la familia Phi-4. Xylolabs no ha entrenado un modelo nuevo: ha aplicado un proceso de cuantización con formato de bloque de coma flotante (block-floating-point, BFP) y empaquetado en tiles Tensix. La asignación de precisión es mixta y selectiva: las capas MLP se cuantizan a `bfloat4_b`, las capas de atención a `bfloat8_b` y el resto de tensores permanecen en BF16, lo que reduce el tamaño total a 4,689 GB empaquetados.

La fidelidad numérica se reporta mediante la divergencia KL media frente al modelo en BF16: **0,050273**, calculada sobre 16.312 posiciones en inglés y coreano. Además, se indica que las capas 0, 16 y 31 alcanzan un PCC (coeficiente de correlación de Pearson) de al menos 0,999988 y que la decodificación greedy coincide con Transformers en 32/32 tokens, lo que sugiere una degradación mínima en la generación. No hay información sobre datos de entrenamiento, RLHF o DPO específicos de esta versión, ya que proceden del modelo base de Microsoft.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Phi-4-mini-instruct.
- Razonamiento, matemáticas y generación de código: capacidades propias de la familia Phi-4-mini (no cuantificadas específicamente en esta ficha).
- Decodificación greedy verificada: coincidencia exacta con Transformers en 32/32 tokens en las pruebas publicadas.
- Ejecución en hardware Tenstorrent Tensix (chips Blackhole `p300c`) mediante `tensix-runner`.
- Soporte de decodificación trazada (traced decode) y de múltiples chips (1, 2 y 4 chips) en las mediciones publicadas.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada para esta versión cuantizada.
- Capacidades multilingües: la model card declara solo inglés; la evaluación KL incluye coreano, pero no se confirma soporte funcional.

## Casos de uso

- **Inferencia de bajo consumo en hardware Tenstorrent**: el modelo está optimizado para chips Blackhole con un TDP de 180 W, con mediciones de 0,629 J/token en configuración de 1 chip; es adecuado para despliegues donde el consumo energético es crítico.
- **Prototipado en TT-QuietBox 2**: permite ejecutar un modelo de la familia Phi-4-mini en estaciones de trabajo con 1, 2 o 4 chips Blackhole, con throughput sostenido de 120-159 tokens/s según la configuración.
- **Evaluación de cuantización BFP**: sirve como referencia para investigar el impacto de `bfloat4_b`/`bfloat8_b` en la calidad de generación, con métricas KL y PCC publicadas.
- **Desarrollo de pipelines con `tensix-runner`**: integrable en flujos de generación de texto mediante el comando `tensix-runner run` sobre el directorio `bfp4-packed/`.
- **Despliegue en entornos con restricciones de memoria**: el paquete de 4,7 GB permite cargar el modelo en dispositivos con menos memoria que la versión BF16 completa.
- **Investigación en aceleradores no NVIDIA**: útil para comparar rendimiento y eficiencia energética frente a GPUs convencionales en tareas de generación de texto.
- **Generación de texto en inglés de uso general**: tareas de resumen, preguntas y respuestas o redacción, siempre que se acepte el soporte limitado a inglés.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Configuracion | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Métricas de fidelidad:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,050273 (16.312 posiciones, ingles y coreano) |
| PCC en capas 0, 16 y 31 | >= 0,999988 |
| Coincidencia greedy decode | 32/32 tokens frente a Transformers |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips.
- **VRAM/memoria**: no se especifica VRAM; el paquete empaquetado ocupa 4,689 GB en disco. El modelo requiere memoria del dispositivo Tensix, no GPU convencional.
- **GPU consumer**: no aplica; estos pesos están formateados como tiles Tensix y no son directamente ejecutables en GPUs NVIDIA/AMD sin desempaquetado previo a BF16.
- **Despliegue**: `tensix-runner` v0.2.0 o superior; también es posible desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- **Throughput**: 120,48 tok/s sostenidos con 1 chip; 158,71 tok/s con 4 chips.
- **Latencia/energía**: 0,629 J/token con 1 chip; 1,278 J/token con 4 chips (el consumo por token aumenta al escalar chips en estas mediciones).
- **Software**: tt-metal / ttnn 0.83.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix | No disponible (base Phi-4-mini) | No disponible | Tenstorrent Blackhole (Tensix) | MIT | Hugging Face (41 descargas) |
| microsoft/Phi-4-mini-instruct | No disponible en esta ficha | No disponible | GPU convencional (BF16) | MIT | Hugging Face (oficial) |
| Versiones GGUF de Phi-4-mini (p. ej. llama.cpp) | No disponible | No disponible | CPU/GPU consumer | MIT (heredada) | Comunidad |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas cuantizadas para otros aceleradores.

## Limitaciones y advertencias

- **Soporte de hardware restringido**: los pesos están empaquetados como tiles Tensix y solo son ejecutables con `tensix-runner` en chips Tenstorrent Blackhole; no funcionan directamente en GPUs o CPUs convencionales.
- **Idioma**: la model card declara únicamente inglés; el uso en otros idiomas no está garantizado.
- **Cuantización agresiva en MLP**: el uso de `bfloat4_b` en capas MLP introduce una divergencia KL media de 0,050273 frente a BF16, lo que puede degradar la calidad en tareas sensibles.
- **Riesgo de alucinación**: heredado del modelo base Phi-4-mini-instruct; no se han publicado evaluaciones específicas de alucinación para esta versión cuantizada.
- **Proyecto comunitario**: no está afiliado ni respaldado por Tenstorrent Inc.; el soporte y mantenimiento dependen de Xylolabs.
- **Madurez**: el repositorio tiene 41 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- **Licencia**: MIT, permisiva para uso comercial, pero se recomienda revisar `NOTICE` y `CODE_LICENSE` del repositorio por cambios respecto al modelo base.
- **Datos incompletos**: no se publican parámetros totales, longitud de contexto ni benchmarks estándar en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
