# zha-chicken/yanwai-santa-edge2x-lert-v2

## Resumen
Yanwai Santa Edge2x-LERT-v2 es un modelo de clasificación de texto en chino desarrollado por zha-chicken, especializado en detección de sarcasmo, ciberacoso, hostilidad y clasificación de emociones desde una perspectiva pragmática y de seguridad juvenil. Está construido sobre el modelo base hfl/chinese-lert-small de HFL y se distribuye bajo licencia Apache-2.0 con un enfoque declarado de "pureza comercial" (sin datos de entrenamiento con licencias no comerciales).

El modelo se posiciona como un "flagship edge" para despliegue en navegador mediante WebAssembly y en dispositivos de recursos limitados, con una arquitectura de 12 capas y dimensión oculta 256 (19,50M parámetros completos en PyTorch; 16,65M con vocabulario podado a 10.000 en ONNX). Su artefacto principal es un ONNX cuantizado a INT8 de 17,39 MiB (15,23 MiB en gzip), con una exportación compañera INT4 de 10,38 MiB.

Su relevancia radica en que combina un tamaño muy reducido con un rendimiento declarado por el autor excepcional en pruebas de detección de sarcasmo contextual (Suite H 22/22) y en un duelo adversarial de 350 turnos sin colapsos, lo que lo hace interesante para aplicaciones de moderación en tiempo real y seguridad infantil en entornos web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like, LERT) de 12 capas, H=256 |
| Parametros totales | 19,50M en PyTorch (V=21.139) / 16,65M en ONNX (V=10.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (SmoothQuant, opset-17, MatMulInteger), INT4 (A8W4 simetrico con bloque 64) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8_sq y int4), tokenizador con vocabulario podado a 10.000 |

## Arquitectura y entrenamiento
El modelo se construye sobre hfl/chinese-lert-small (un encoder tipo BERT optimizado para chino) y se reorganiza como un encoder de 12 capas con dimensión oculta 256, lo que supone el doble de profundidad que el modelo anterior de la serie (6L minirbt-h288). El autor emplea una técnica llamada "SmoothQuant" para la cuantización INT8 de operaciones MatMul, evitando la deriva típica de la cuantización INT4 en el artefacto principal. También se exporta una variante INT4 con bloque 64 y esquema A8W4 simétrico para entornos aún más restrictivos.

La información sobre datos de entrenamiento es escasa: se menciona un "v14_pragmatics_pack_v2" con pares estratificados de "ctx_flip" y una "feature_version=14", así como campas de destilación desde un modelo "DeepSeek" (en la variante v3 de 14B). No se detallan el número de tokens, la composición del dataset, ni si se utilizó RLHF o DPO. El autor enfatiza una certificación de "zero-leakage" con respecto a corpus con licencia no comercial y ausencia de texto de entrenamiento de DeepSeek en el modelo principal.

## Capacidades
- Clasificación de sarcasmo en chino, incluyendo casos contextuales y cambios de dominio, con etiquetas de tipo "flags".
- Detección de ciberacoso y hostilidad en interacciones sociales en línea (hilos de conversación).
- Clasificación de emociones y análisis de pragmática del lenguaje.
- Moderación de contenido orientada a seguridad juvenil.
- Modo de clasificación "standalone" (texto aislado) y "event" (con contexto previo).
- Soporte multilingüe: únicamente chino (zh).
- Capacidad de ejecución en navegador mediante onnxruntime-web 1.20.1 (WASM) y en CPU nativa.
- No se menciona soporte de tool calling, agentes autónomos ni visión.

## Casos de uso
- Moderación en tiempo real de comentarios en redes sociales infantiles y juveniles: el modelo clasifica hostilidad y acoso en milisegundos (3,53 ms de mediana en CPU, 23,56 ms en WASM), lo que permite filtrar antes de la publicación.
- Detección de sarcasmo en foros y comunidades chinas: al analizar el contexto previo (dominio "event"), puede distinguir cumplidos irónicos de críticas encubiertas, relevante para sistemas de reputación y algoritmos de contenido.
- Filtrado de ciberacoso en plataformas educativas o mensajería escolar: integrado en un pipeline de moderación, detecta agresiones indirectas y exclusión social antes de que lleguen al destinatario.
- Protección de menores en aplicaciones de chat: su tamaño (17,39 MiB) permite ejecutarlo en el navegador del usuario sin enviar datos a servidores, cumpliendo requisitos de privacidad.
- Análisis de conversaciones en dispositivos de borde (smartwatches, IoT): la versión INT8 corre en WebAssembly y en CPU de consumo, útil para alertas de hostilidad en tiempo real sin conexión.
- Análisis de satisfacción en encuestas o reseñas: clasifica emociones y sarcasmo para detectar opiniones genuinas frente a ironía en comentarios de productos.
- Investigación en pragmática computacional: como modelo de referencia (benchmark) para experimentos de detección de sarcasmo en chino con bajo coste computacional.

## Benchmarks y rendimiento

| Benchmark | Resultado (INT8 / PT) | Comparativa con yanwai-v12-tiny-h288 |
|---|---|---|
| Tsinghua COLD test (5.323) | AUC 0,8987 (PT 0,8989) · BalF1 0,6560 · BalFPR 6,3% · anti_bias 18,9% · ConFPR 1,9% | +4,04 pt AUC / +5,80 pt BalF1 |
| STAIR-BUPT SCCD social_thread (38.999) | CommAUC 0,8449 (Exp 0,8581 / Imp 0,7476) · BalR 24,6% / BalF1 37,0% · TPR@5% 35,8% · SesT10 F1 0,9041 | no disponible más detalle |
| Suite H (22 pares contexto) | 22/22 TP · 0/22 FP · ROC AUC 1,0000 · Sarc 13/14 | no disponible |
| Duelo adversarial DeepSeek (350 turnos) | 350/350 sin colapsos · 42/100 roturas (12,0%/turno) · 0/10 en positive_praise_irony y fp_trap_neutral_banter | no disponible |
| ToxiCloakCN unseen | 0,7985 / 0,7585 · +6,03 pt h_kw frente a v12-tiny | +6,03 pt |
| IM8 / 31P | 8/8 · 31/31 | no disponible |
| Live-30 / 119-Replay | 26/30 · 64/119 (53,8%) | no disponible |
| Exportación INT4 (referencia) | COLD 0,8979 · BalF1 0,6643 · WASM 29,68 ms · anti_bias 18,0% | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: 17,39 MiB (INT8 ONNX) o 10,38 MiB (INT4 ONNX); en PyTorch FP32, aproximadamente 80 MB para los 19,5M pesos más overhead.
- GPU recomendadas: no es necesaria GPU. Funciona en CPU de 1 a 4 hilos; latencias nativas de 3,53 / 8,36 / 9,55 ms (4 hilos, 6/41/50 tokens) y 4,82 / 6,05 ms (1 hilo, mediana/evento).
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU; también en navegador vía WASM (23,56 ms medio / 28,15 ms evento, carga 318 ms).
- Opciones de despliegue: ONNX Runtime (nativo y onnxruntime-web 1.20.1 para WASM), Transformers con trust_remote_code=True, y el predictor propio zhtone.onnx_predictor (requiere onnxruntime y numpy). No se mencionan vLLM, llama.cpp ni Ollama.
- Throughput no disponible; las latencias indicadas permiten decenas de clasificaciones por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (COLD AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-santa-edge2x-lert-v2 | 19,50M (PT) / 16,65M (ONNX) | no disponible | 0,8987 (INT8) | Apache-2.0 | Hugging Face + GitHub |
| yanwai-v12-tiny-h288 | no disponible | no disponible | ~0,858 (4 pt menos) | Apache-2.0 (presumible) | mismo repositorio |
| yanwai-santa-edge2x-lert-v3 | ~14B (distilado de DeepSeek) | no disponible | BalF1 0,673 en COLD (versión más alta) | no disponible en la información | Hugging Face |
| hfl/chinese-lert-small | ~19M (aprox.) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Modelo entrenado exclusivamente en chino; no funciona en castellano ni en otros idiomas.
- El autor declara métricas muy altas en pruebas propias (Suite H, duelo adversarial); no se dispone de validación independiente ni de resultados en benchmarks estándar externos aparte de COLD y SCCD.
- Riesgo de alucinación en clasificación: al ser un modelo discriminativo pequeño, puede clasificar erróneamente textos ambiguos o dominios fuera de su entrenamiento; se recomienda umbral conservador en producción.
- Sesgos: el modelo reporta un "anti_bias 18,9%", lo que indica una tasa de sesgo residual no nula que debe monitorizarse en contextos sensibles.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara "pureza comercial" basada en la ausencia de datos no comerciales; conviene verificar la procedencia de los datos de entrenamiento si se requiere compliance estricta.
- El código personalizado requiere trust_remote_code=True, lo que implica ejecutar código del autor; auditar antes de desplegar en entornos críticos.
- La longitud de contexto no está publicada; no se recomienda usar el modelo con conversaciones muy largas sin validar el truncamiento.
- La ventana de WASM (23,56 ms) limita el uso en aplicaciones de baja latencia con texto extenso por debajo de 50 tokens.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-lert-v2
- Modelo base: https://huggingface.co/hfl/chinese-lert-small
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release oficial: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
- Demo en navegador (Space): https://huggingface.co/spaces/zha-chicken/yanwai
- Versión hermana v3: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-lert-v3
- Paper de COLD: no disponible en la información proporcionada
- Paper de SCCD: no disponible en la información proporcionada
