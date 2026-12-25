# nxtlvltech/DBlaze-FT-Hy4.1-Flash

## Resumen

DBlaze-FT-Hy4.1-Flash (V3) es un drafter especulativo ajustado (fine-tuned) a partir de DFly2.1 para acelerar la inferencia del modelo Tencent Hy4.1-flash en cuantización INT4. Lo desarrolla nxtlvltech y se distribuye como un componente complementario ("drop-in") del motor de inferencia B-Line (v1.5.6+), apuntando específicamente a hardware Intel Arc Pro B70 y B60.

El modelo no genera respuestas por sí mismo: actúa como borrador de tokens que el modelo principal verifica de forma matemáticamente sin pérdida (lossless) bajo decodificación especulativa. Se entrenó con un esquema de dos etapas de Entropy-Snapping (KL + TV(p_0.95)) y calibración de la cabeza de confianza sobre 11.989 secuencias multi-dominio limpias, sin solapamiento con los benchmarks de evaluación.

Su relevancia actual radica en que mejora el rendimiento extremo a extremo entre un 4,0 % y un 13,4 % (hasta +21,5 % en tareas de herramientas) frente al drafter estándar DFly2.1, manteniendo compatibilidad exacta con el esquema `dfly21.safetensors` (131/131 claves) y sin cambios en los flags de CLI por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFly2.1 (fine-tuned); modelo base Tencent Hy4.1-flash en INT4 |
| Parametros totales | no disponible (tamaño del repo: 1,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (4x Arc Pro B70) o 131.072 tokens (1x Arc Pro B70), según ejemplo de despliegue |
| Tipos de cuantizacion | El modelo base se ejecuta en INT4-Main, IQ2_XXS (46 GB) y ZE-8 (int4); el drafter se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (licencia personalizada, no estándar) |
| Formato de pesos | safetensors (`dfly21.safetensors`, SHA256 `bfaec8fba702858be0ab79366f4b5f64c1540b4c952572b0b762bb8c9138af8b`) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo basado en la arquitectura DFly2.1, ajustado (fine-tuned) como componente "drop-in" compatible con el esquema `dfly21.safetensors` (131/131 coincidencias exactas con el stock) y sin cambios en los flags de la CLI de B-Line en el valor por defecto `--drafter-cut 0.05`. Se entrenó con dos etapas: Entropy-Snapping (KL + TV(p_0.95)) seguido de calibración de la cabeza de confianza, empleando 11.989 secuencias multi-dominio limpias con solapamiento nulo respecto a los benchmarks de evaluación.

El entrenamiento se orientó a la decodificación especulativa sobre el modelo Tencent Hy4.1-flash en INT4, con verificación matemáticamente sin pérdida (`FAULT_DELTA = 0`). Se validó en 8/8 configuraciones de hardware/modo/temperatura, 16/16 celdas de dominio a T=1.0 (31/32 total) y 4/4 comprobaciones SHA256SUMS, lo que indica una integración fiable con el ecosistema B-Line v1.5.6+.

## Capacidades

- Aceleración de decodificación especulativa: genera borradores de tokens que el modelo principal Hy4.1-flash verifica de forma lossless.
- Soporte multi-dominio: fue entrenado y evaluado en código, matemáticas, tareas de herramientas (tool) y chat.
- Mejoras verificadas por dominio: Tool +21,5 %, Code +12,8 %, Math con pico de 167,7 tok/s (configuración 4x B70, INT4-Main, T=1.0).
- Integración "drop-in" en B-Line: funciona con cualquier paquete del repo `nxtlvltech/Tencent-Hy4.1-Flash-B-Line`.
- Compatibilidad con Intel Arc Pro B70 y B60, tanto en configuraciones de 4 GPU como de 1 GPU.
- Funciona en modos Lineal (`exact`) y ZE-8 (`int4`), a temperaturas T=0.0 y T=1.0.
- Capacidad de visión delegada al modelo vision (`Vision-Hy41`), no al drafter.
- Idiomas: no disponible (no se documenta soporte multilingüe específico del drafter).

## Casos de uso

- Servicio de inferencia de código en producción: al desplegar Hy4.1-flash con DBlaze V3 en 4x Arc Pro B70 se obtiene un +12,8 % de ganancia en código (139,0 tok/s promedio, 237,0 de pico), adecuado para completar código en editores o CI/CD con leads bajos.
- Agentes con uso intensivo de herramientas: la ganancia del +21,5 % en Tool sobre hardware B70 mejora pipelines de function calling y agentes multi-paso donde las pausas entre herramientas penalizan la latencia.
- Razonamiento matemático acelerado: pico de 167,7 tok/s en Math a T=1.0 con INT4-Main, útil para asistentes de resolución paso a paso donde la longitud de salida es elevada.
- Despliegue en nodos de borde con una sola GPU: con 1x Arc Pro B70 + 64 GB RAM y modelo IQ2_XXS (46 GB) se obtienen 45,3–46,7 tok/s (pico 68,7), viable para chat y asistentes locales.
- Atención al cliente o chatbots multi-turno: el contexto de hasta 262.144 tokens permite mantener conversaciones largas manteniendo el throughput mediante decodificación especulativa.
- Inferencia lossless en entornos regulados: al ser verificación exacta (`FAULT_DELTA = 0`), es apta para aplicaciones donde no se tolera degradación estocástica respecto al modelo base.
- Aceleración de baterías de evaluación y benchmarks: permite reducir el tiempo total de ejecución de evaluaciones sobre Hy4.1-flash sin cambiar el modelo de referencia.

## Benchmarks y rendimiento

Resultados verificados en vivo frente a DFly2.1 stock (B-Line v1.5.6, `FAULT_DELTA = 0`, `--lookup 0 --copy-lookup 0`, `--drafter-cut 0.05`):

| Hardware y modo | Temp | Stock DFly2.1 (R/R2) | DBlaze V3 avg (med/pico) | Ganancia E2E |
|---|---:|---:|---:|---:|
| 4x Arc Pro B70, INT4-Main, Linear (exact) | T=1.0 | 119,4 / 125,8 tok/s | 139,0 tok/s (138,1 / 211,8) | +13,4 % |
| 4x Arc Pro B70, INT4-Main, Linear (exact) | T=0.0 | 124,6 / 128,8 tok/s | 140,9 tok/s (147,3 / 237,0) | +11,3 % |
| 4x Arc Pro B70, INT4-Main, ZE-8 (int4) | T=1.0 | 125,7 / 123,1 tok/s | 133,4 tok/s (133,8 / 206,6) | +7,2 % |
| 4x Arc Pro B70, INT4-Main, ZE-8 (int4) | T=0.0 | 126,2 / 124,0 tok/s | 130,2 tok/s (134,7 / 181,6) | +4,0 % |
| 1x Arc Pro B70, 46 GB IQ2_XXS + hy41.xrc, Linear | T=1.0 | 41,6 / 42,1 tok/s | 45,3 tok/s (46,8 / 68,7) | +8,4 % |
| 1x Arc Pro B70, 46 GB IQ2_XXS + hy41.xrc, Linear | T=0.0 | 41,9 / 41,9 tok/s | 46,7 tok/s (47,5 / 67,7) | +11,5 % |
| 1x Arc Pro B70, 46 GB IQ2_XXS + hy41.xrc, ZE-8 | T=1.0 | 41,2 / 42,3 tok/s | 44,7 tok/s (46,1 / 62,6) | +7,0 % |
| 1x Arc Pro B70, 46 GB IQ2_XXS + hy41.xrc, ZE-8 | T=0.0 | 41,4 / 42,1 tok/s | 45,9 tok/s (47,3 / 65,2) | +10,0 % |

Mejoras por dominio a T=1.0 (4x B70, INT4-Main, Linear): Tool +21,5 %, Code +12,8 %, Math con pico de 167,7 tok/s. Victorias en 8/8 brazos de hardware/modo/temperatura y 16/16 celdas de dominio a T=1.0 (31/32 en total). No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: repositorio de 1,3 GB en safetensors; el modelo principal Hy4.1-flash en INT4 exige mucha más memoria (hasta 128 GB en 4x Arc Pro B70 para INT4-Main; 46 GB en IQ2_XXS para 1x B70 + 64 GB de RAM).
- GPU recomendadas: Intel Arc Pro B70 (y B60 según etiquetas); el modelo está optimizado para el stack ZE y para B-Line.
- Configuraciones probadas: 4x Arc Pro B70 (128 GB) y 1x Arc Pro B70 (32 GB) + 64 GB RAM.
- Cabe en consumer GPU: no disponible (las GPUs validadas son Arc Pro B70/B60 de datacenter/workstation en el ecosistema Intel).
- Opciones de despliegue: motor B-Line (v1.5.6+) con `--drafter-model` apuntando a la carpeta; no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 139,0 tok/s de promedio y 237,0 de pico en 4x B70; 45,3–46,7 tok/s con 1x B70 e IQ2_XXS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (relativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBlaze-FT-Hy4.1-Flash V3 | no disponible (repo 1,3 GB) | hasta 262.144 (según despliegue) | +4 % a +13,4 % E2E vs DFly2.1 | Tencent Hy 1.0 | Hugging Face, integración B-Line |
| DFly2.1 (stock) | no disponible | no disponible | línea base (41,2–126,2 tok/s en las pruebas) | no disponible | drafter por defecto en B-Line |
| Modelo principal tencent/Hy4.1-flash-INT4 | no disponible | hasta 262.144 (en B-Line) | verificado por DBlaze; sin drafter ~119–126 tok/s en 4x B70 | Tencent Hy 1.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de propósito general: solo produce borradores para decodificación especulativa; no responde consultas de forma autónoma.
- Dependencia del motor B-Line (v1.5.6+) y del modelo base tencent/Hy4.1-flash-INT4; no es portable a otros stacks sin adaptación.
- Licencia Tencent Hy License 1.0 (no estándar, "other"): es necesario revisar los términos comerciales antes de desplegarlo en producción.
- Hardware restringido: las pruebas se realizaron exclusivamente sobre Intel Arc Pro B70; el rendimiento en otras GPU no está validado.
- Todas las métricas de régimen (tok/s, ganancias) provienen del autor y no han sido verificadas de forma independiente; el modelo registra 0 descargas y 0 likes en el momento de la publicación.
- Idiomas soportados no documentados: los benchmarks cubren código, matemáticas, tool y chat sin detallar cobertura idiomática.
- Riesgo de alucinación: inherente al modelo base Hy4.1-flash; la decodificación especulativa es lossless, por lo que no introduce alucinación adicional por sí misma.
- Contexto máximo (262.144 tokens) depende del paquete de modelo y del hardware; en configuraciones de 1x B70 se reduce a 131.072.
- Sesgos: no se documentan análisis de sesgo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/DBlaze-FT-Hy4.1-Flash
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Paquetes Hy4.1-flash B-Line: https://huggingface.co/nxtlvltech/Tencent-Hy4.1-Flash-B-Line
- Licencia Tencent Hy 1.0: disponible en el repositorio (`LICENSE` y `LICENSE-NOTICE.md`)
