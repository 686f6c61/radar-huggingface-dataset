# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA es una cuantizacion GGUF de tercera generacion (perfil V2 High) del modelo Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA. Se trata de un paquete de inferencia optimizado con el runtime propio L0xRE-NEXT v0.3.0, no de un modelo entrenado desde cero: combina un target model cuantizado a QSA, un draft model INT4-Q4_K para decodificacion especulativa DFlash2, una cabeza de borrador y un proyector de vision a demanda, todo orientado a GPUs de 24 GB o superiores.

Su relevancia estriba en el compromiso entre tamano y precision: el artefacto principal pesa 18,4 GB (17,15 GiB en memoria, con 16,12 GiB en GPU y 1,03 GiB de `token_embd.weight` en CPU) y declara una ventana de contexto de 512K. La model card reporta una divergencia KLD media de 0,0063 frente a BF16 en WikiText-2 65K, lo que sitúa esta cuantizacion por debajo del umbral habitual de perdida perceptible en modelos de este tamano.

El proyecto es muy reciente (repositorio creado el 23 de diciembre de 2026, actualizado el 28 de diciembre de 2026) y con adopcion baja (450 descargas, 1 like). La licencia es "other", sin especificar los terminos exactos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa DFlash2 (draft model INT4-Q4_K, `n_max=7`, arboles de borrador de cuatro ramas); arquitectura del modelo base no detallada |
| Parametros totales | 10.742.549.005 (metadatos del Hub); el nombre comercial indica 30B, dato no confirmado en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K (segun tag `512k-context`) |
| Tipos de cuantizacion | QSA (target V2 High, con ESCHA y 48 tensores `Q8_0` del trunk), INT4 Q4_K (draft DFlash2 y proyector de vision), Q8_0 (`conv_proj` en el draft) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | GGUF (multifile: target, draft, draft-head, mmproj) |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base Muse Glimmer 1.5 30B en la informacion proporcionada: no se declaran numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o RL. Lo que si se documenta es la cadena de cuantizacion posterior realizada por el autor.

La cuantizacion V2 High emplea el esquema QSA con ESCHA y mantiene 48 tensores del trunk en `Q8_0`, lo que eleva la precision de las capas criticas frente a una cuantizacion uniforme. Se acompaña de un draft model cuantizado a INT4 Q4_K que alimenta la decodificacion especulativa DFlash2 con arboles de cuatro ramas y hasta siete tokens por paso. El proyector de vision (mmproj) se carga a demanda, de modo que el presupuesto de VRAM del uso solo texto no se ve penalizado por las capacidades multimodales. El autor publica tambien un fichero de recepcion de cuantizacion y una verificacion anti-bucle ejecutada sobre 36 semillas.

## Capacidades

- Generacion de texto conversacional (pipeline etiquetado como `conversational`).
- Decodificacion especulativa DFlash2 con arboles de borrador de cuatro ramas, lo que acelera la generacion cuando el runtime dispone del draft compatible.
- Soporte multimodal: incluye proyector de vision INT4 (`mmproj`) cargable a demanda.
- Contexto declarado de 512K tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`) dentro del runtime L0xRE-NEXT.
- No se documentan en la informacion disponible: tool calling, function calling, modo agente, capacidades de audio ni etiquetas think.

## Casos de uso

- Analisis de documentos extensos en una sola pasada: con 512K de contexto, el modelo puede ingerir contratos, expedientes o informes completos sin troceado externo, evitando perdidas de coherencia entre fragmentos.
- Atencion al cliente con historial largo: el modelo mantiene conversaciones multi-turno de cientos de miles de tokens, util cuando se necesita arrastrar contexto de sesiones previas sin resumen.
- Asistente de codigo sobre repositorios medianos: el contexto de 512K permite pasar ficheros completos y preguntar por fallos, aunque la ausencia declarada de tool calling limita la integracion directa en pipelines de CI/CD.
- Analisis de imagenes acompanadas de texto: cargando el `mmproj` INT4 en demandase puede describir diagramas, capturas o documentos escaneados junto a instrucciones largas.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con 16,12 GiB en GPU y 1,03 GiB de embeddings en CPU, es viable en tarjetas como RTX 3090 o RTX 4090, lo que hace accesible un modelo de clase 30B en hardware de consumo.
- Generacion de contenido en castellano o multilingue: pendiente de validar, dado que la model card no detalla idiomas soportados; debe probarse antes de comprometerse en produccion.
- Investigacion sobre cuantizacion y decodificacion especulativa: los ficheros `build_receipt_v2_high_qsa.json` y `loop_gate_v2_high.json` permiten reproducir comparativas de KLD y comprobar el comportamiento anti-bucle.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card:

| Metrica | V2 High | V1 SweetSpot (referencia) |
|---|---|---|
| WikiText-2 65K KLD medio vs BF16 | 0,0063 | 0,0098 |
| WikiText-2 65K Top-1 | 96,64% | no disponible |
| WikiText-2 65K PPL | 8,372 | no disponible |
| Mixed 65K KLD medio | 0,0055 | no disponible |
| Mixed 65K Top-1 | 97,68% | no disponible |
| Club 3090 N/150 | 132/150 (low), 127/150 (xhigh), pass@3 135 | no disponible |
| Throughput RTX 5090 | 131,5 t/s | no disponible |
| Bucles en 36 ejecuciones multi-semilla | 0 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,12 GiB en GPU para el target V2 High, mas 1,03 GiB de `token_embd.weight` en CPU; el autor recomienda 24 GB de VRAM o mas para el perfil `glimmer-high`.
- Artefactos adicionales: draft INT4 1,78 GB, draft-head 65 MB, proyector de vision INT4 1,66 GB; el total en disco del repositorio es de 39,9 GB.
- GPU compatibles: RTX 3090 (24 GB) segun la evaluacion Club 3090 del propio autor; RTX 5090 verifica 131,5 t/s. No se declaran datos de A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores.
- Motores de despliegue: runtime propietario L0xRE-NEXT v0.3.0+ para el target V2 High; la variante V1 SweetSpot se conserva para compatibilidad con v0.2.0-v0.2.3. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: no disponible salvo el throughput de 131,5 t/s en RTX 5090 reportado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA | 10,74B en metadatos (nombre 30B) | 512K | KLD 0,0063 vs BF16 en WikiText-2 65K | other | GGUF, runtime L0xRE-NEXT |
| L0xRE-Muse-Glimmer-1.5-30B (V1 SweetSpot) | mismo base | 512K | KLD 0,0098 vs BF16 | other | GGUF, runtime v0.2.x |
| Modelo Muse Glimmer 1.5 30B en BF16 | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de 30B en GGUF (p. ej. familias Llama, Qwen) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con modelos de terceros.

## Limitaciones y advertencias

- La licencia "other" no detalla los terminos; no se puede afirmar permisos de uso comercial sin consultar el documento de licencia del repositorio.
- La cifra de parametros del Hub (10,74B) no cuadra con el nombre comercial 30B; conviene verificar la configuracion del modelo antes de dimensionar presupuestos de memoria.
- El runtime es propio (L0xRE-NEXT v0.3.0+) y no se declara compatibilidad con motores estandar como llama.cpp o vLLM, lo que limita la portabilidad.
- Es un artefacto de cuantizacion con perdida: la KLD media de 0,0063 frente a BF16 implica degradacion no nula en tareas sensibles a precision.
- No se documentan idiomas soportados, tool calling ni habilidades de agente; no asumirlas en produccion.
- La ventana de 512K debe validarse empiricamente: la model card no acompana benchmarks de recuperacion en contexto largo.
- Repositorio muy reciente y con 1 like y 450 descargas: escasa validacion por parte de la comunidad.
- Uso de etiquetas think no confirmado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA
- Notas de version y descargas del runtime L0xRE-NEXT v0.3.0: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.3.0
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
