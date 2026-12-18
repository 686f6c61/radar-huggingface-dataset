# Yektsu/Kutsukey-Bilge-9B-Omni-v3.1-GGUF

## Resumen

Kutsukey-Bilge-9B-Omni-v3.1-GGUF es una cuantización en formato GGUF del modelo Kutsukey-Bilge-9B-Omni-v3.1, un ajuste fino comunitario desarrollado por el usuario Yektsu sobre la base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. El modelo está orientado a turco e inglés y combina tres modos de funcionamiento: respuesta directa, razonamiento con etiquetas think y llamada a herramientas mediante etiquetas tool_call. Con 9.031.693.312 parámetros y una arquitectura derivada de Qwen3, el modelo se distribuye exclusivamente en GGUF con calibración IMATRIX para cuantizaciones Q4_K_M y Q5_K_M, lo que facilita su despliegue en GPUs de consumo.

La relevancia de este modelo radica en su enfoque en el ecosistema turco, con benchmarks específicos en GSM8K-TR y pruebas de tool calling con herramientas no vistas durante el entrenamiento. El ajuste se realizó en dos fases: una primera con ~20.500 ejemplos TR/EN en BF16 LoRA (r=32, alpha=32) y una segunda fase de micro-parche con ~1.900 ejemplos para corregir fugas de HTML/emojis y bucles excesivos en el bloque de razonamiento. El repositorio GGUF ocupa 21,6 GB e incluye cuantizaciones Q4_K_M, Q5_K_M y Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (según tags del repositorio) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (IMATRIX), Q5_K_M (IMATRIX), Q8_0 (estándar) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-license-1.0 (license: other) |
| Formato de pesos | GGUF (repositorio BF16 separado en Yektsu/Kutsukey-Bilge-9B-Omni-v3.1) |

## Arquitectura y entrenamiento

El modelo se construye sobre BILGEM-AI/Bilge-9B-base, una arquitectura transformer de tipo Qwen3 con 9.031 millones de parámetros. El ajuste comunitario se realizó en dos etapas documentadas en la model card. La primera fase (v3) empleó un conjunto de datos de aproximadamente 20.500 ejemplos en turco e inglés con mezcla de respuestas directas, razonamiento con etiquetas think y llamadas a herramientas con etiquetas tool_call. Se aplicó LoRA en BF16 con r=32 y alpha=32, junto con un entrenamiento quirúrgico de las etiquetas tool_call sobre ranuras de tokens especiales no utilizadas (id=6 e id=7). La segunda fase (patch_v3_1) consistió en un micro-parche con ~1.900 ejemplos sin truncar (<=896 tokens), tasa de aprendizaje 1.5e-5, r=16, alpha=32 y 1 época, orientado a eliminar fugas de HTML/emojis y bucles excesivos en el bloque de razonamiento.

La cuantización GGUF se realizó con calibración IMATRIX para los formatos Q4_K_M y Q5_K_M, con 60 chunks y 252 tensores, obteniendo una perplejidad de calibración de PPL = 3.9397 ± 0.09312. El formato Q8_0 se generó con cuantización estándar. La model card indica que el modelo soporta tres modos de operación diferenciados por prompt de sistema: directo, razonamiento con etiquetas think y tool calling con etiquetas tool_call. También se documenta una verificación de doble BOS (Gate 0, secuencia [0, 0]) que pasa en todas las versiones GGUF.

## Capacidades

- Generación de texto conversacional en turco e inglés con modo directo.
- Razonamiento paso a paso mediante etiquetas think, con soporte para problemas matemáticos (evaluado en GSM8K-TR).
- Llamada a herramientas (tool calling) mediante etiquetas tool_call con argumentos en JSON, incluyendo herramientas no vistas durante el entrenamiento.
- Modo de abstención: el modelo puede rechazar llamadas a herramientas cuando la consulta es negativa o no aplica.
- Soporte multilingüe limitado a turco e inglés.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Capacidad de razonamiento multi-paso dentro del bloque think.
- No se documentan capacidades de visión, audio ni agentes autónomos complejos.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con modo directo, usando el prompt de sistema adecuado para respuestas concisas y sin fugas de etiquetas (100% de zero tag leak en las pruebas de higiene en modo directo).
- Integración de herramientas en asistentes turcos: con una tasa de 86,67% de strict pass en Q5_K_M sobre herramientas no vistas, es adecuado para asistentes que deban invocar APIs externas con esquemas JSON validados (100% JSON válido en las pruebas).
- Resolución de problemas matemáticos en turco: el modo de razonamiento con etiquetas think alcanza un 70% de exactitud en GSM8K-TR (Q5_K_M), lo que lo hace útil para tutores educativos o asistentes de cálculo en turco.
- Despliegue en GPUs de consumo: la cuantización Q4_K_M ocupa 5,2 GB y requiere ~8,22 GiB de VRAM, lo que permite ejecutarlo en una RTX 5060 Ti de 16 GB con 71,90 tok/s de generación.
- Pipelines de CI/CD con validación de esquemas: el modelo genera llamadas a herramientas con envoltura id=6/7 en el 100% de los casos positivos, lo que facilita el parseo determinista en pipelines automatizados.
- Asistentes de código con razonamiento en inglés: aunque no se reportan benchmarks de código, el soporte de inglés y el modo think permiten usarlo en tareas de razonamiento técnico en inglés.
- Sistemas de abstención controlada: en consultas negativas, el modelo logra un 100% de clean EOS, lo que permite usarlo en sistemas donde deba rechazar peticiones fuera de dominio sin generar texto basura.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron en una RTX 5060 Ti de 16 GB con llama.cpp b13269 (CUDA 13.5), decodificación greedy (temperature=0.0, top_k=1, top_p=1.0, min_p=0.0, repeat_penalty=1.0, seed=42).

### Zero-shot unseen tools + abstention (100 preguntas: 75 positivas + 25 negativas)

| Modelo / Quant | Strict Pass (Pos) | Envelope (id=6/7) | JSON Valid | Tool Name | Schema Valid | Args Match | Clean EOS (Pos) | Abstention (Neg) | Clean EOS (Neg) |
|---|---|---|---|---|---|---|---|---|---|
| Q4_K_M (IMATRIX) | 84,00% (63/75) | 100,00% (75/75) | 100,00% (75/75) | 96,00% (72/75) | 94,67% (71/75) | 85,33% (64/75) | 100,00% (75/75) | 0,00% (0/25) | 100,00% (25/25) |
| Q5_K_M (IMATRIX) | 86,67% (65/75) | 100,00% (75/75) | 100,00% (75/75) | 96,00% (72/75) | 94,67% (71/75) | 88,00% (66/75) | 100,00% (75/75) | 0,00% (0/25) | 100,00% (25/25) |
| Q8_0 | 84,00% (63/75) | 100,00% (75/75) | 100,00% (75/75) | 96,00% (72/75) | 94,67% (71/75) | 85,33% (64/75) | 100,00% (75/75) | 0,00% (0/25) | 100,00% (25/25) |
| BF16 | no medido | no medido | no medido | no medido | no medido | no medido | no medido | no medido | no medido |

### Razonamiento con etiquetas think — GSM8K-TR (100 preguntas, seed=42, max_tokens=1024)

| Modelo / Quant | Exact Accuracy | Valid think | <1024 tok completados | Tokens medios |
|---|---|---|---|---|
| BILGEM-AI/Bilge-9B-base (oficial) | 51,48% | no disponible | no disponible | no disponible |
| Q4_K_M (IMATRIX) | 67,00% (67/100) | 91,00% (91/100) | 89/100 | 458,0 |
| Q5_K_M (IMATRIX) | 70,00% (70/100) | 95,00% (95/100) | 93/100 | 446,3 |
| Q8_0 | 69,00% (69/100) | 90,00% (90/100) | 90/100 | 470,7 |
| BF16 | no medido | no medido | no medido | no medido |

### Higiene en modo directo (40 preguntas: 25 TR + 15 EN)

| Modelo / Quant | Clean EOS | Zero Tag Leak | Zero Emoji Leak | Tokens medios |
|---|---|---|---|---|
| Q4_K_M (IMATRIX) | 97,50% (39/40) | 100,00% (40/40) | 100,00% (40/40) | 111,5 |
| Q5_K_M (IMATRIX) | 97,50% (39/40) | 100,00% (40/40) | 100,00% (40/40) | 100,2 |
| Q8_0 | 95,00% (38/40) | 100,00% (40/40) | 100,00% (40/40) | 108,2 |
| BF16 | no medido | no medido | no medido | no medido |

### Rendimiento GGUF (llama-bench -p 512 -n 128 -ngl 99 -r 3, RTX 5060 Ti)

| Archivo | Tamaño | Método | Prompt pp512 (tok/s) | Generación tg128 (tok/s) | VRAM |
|---|---|---|---|---|---|
| Q4_K_M | 5,2 GB | IMATRIX | 3470,04 | 71,90 | ~8,22 GiB |
| Q5_K_M | 6,1 GB | IMATRIX | 3167,00 | 63,59 | ~9,10 GiB |
| Q8_0 | 9,0 GB | Estándar | 3238,57 | 41,69 | ~12,84 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,22 GiB (Q4_K_M), ~9,10 GiB (Q5_K_M), ~12,84 GiB (Q8_0).
- GPU recomendadas: RTX 5060 Ti de 16 GB (medida de referencia), cualquier GPU con 10 GB o más de VRAM para Q4_K_M y Q5_K_M; 16 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti, RTX 4070 Ti, RTX 4080, RTX 4090 y GPUs con 12 GB o más para Q4_K_M.
- Opciones de despliegue: llama.cpp (medido con b13269 y CUDA 13.5), compatible con endpoints de Hugging Face; no se documenta soporte explícito para vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: 71,90 tok/s de generación con Q4_K_M, 63,59 tok/s con Q5_K_M, 41,69 tok/s con Q8_0; prompt processing de 3470,04 tok/s (Q4_K_M), 3167,00 tok/s (Q5_K_M) y 3238,57 tok/s (Q8_0) en RTX 5060 Ti.
- Ajustes de inferencia recomendados: temperature=0.6, top_p=0.95 (la model card se corta en ese punto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kutsukey-Bilge-9B-Omni-v3.1-GGUF | 9,03B | no disponible | GSM8K-TR 70% (Q5_K_M); tool calling 86,67% strict pass | bilge-community-license-1.0 | GGUF en HF |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | GSM8K-TR 51,48% (oficial) | no disponible | HF (base) |
| Yektsu/Kutsukey-Bilge-9B-Omni-v3.1 | 9,03B | no disponible | no disponible (BF16 sin medir) | bilge-community-license-1.0 | BF16 en HF |

No se dispone de datos de otros modelos comparables de la misma categoría (9B, turco/inglés, tool calling) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado métricas de alucinación; el modelo es un ajuste comunitario sobre una base de 9B, por lo que el riesgo existe en tareas abiertas.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información proporcionada; los ejemplos de entrenamiento se limitaron a <=896 tokens en la fase de parche.
- Limitaciones de idioma: solo turco e inglés; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: bilge-community-license-1.0 (license: other); es necesario revisar el archivo LICENSE del repositorio para uso comercial. La model card indica que es un trabajo comunitario independiente sin vinculación, aprobación ni certificación de TÜBİTAK o TÜBİTAK BİLGEM.
- Caveats para producción: el modelo no ha sido medido en BF16 (solo cuantizaciones GGUF); la abstención en consultas negativas es del 0% (no rechaza activamente, aunque termina limpiamente con EOS en el 100% de los casos negativos); el modo tool calling depende de las ranuras de tokens id=6 e id=7, lo que requiere que el runtime respete esa configuración.
- La model card se corta en la sección de ajustes de inferencia recomendados, por lo que no se dispone de la configuración completa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1-GGUF
- Repositorio BF16: https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
