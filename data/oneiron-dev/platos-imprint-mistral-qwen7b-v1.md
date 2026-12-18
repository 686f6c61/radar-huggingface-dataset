# oneiron-dev/platos-imprint-mistral-qwen7b-v1

## Resumen
Plato's Imprint (v4) es un conjunto de artefactos de interpretabilidad mecanística y edición de modelos publicado por Oneiron que permite transferir conocimiento factual entre dos familias de modelos distintas —Mistral-7B-v0.1 y Qwen2.5-7B— sin realizar ningún paso de gradiente sobre los pesos ni usar LoRA. El método combina puentes lineales whitened-Procrustes entre trayectorias de ambos modelos, consolidación de pesos en el espacio nulo (Dual-Site AlphaEdit) y un operador de borrado ciego denominado Key-Deconvolved Blind Reversal (KDBR) con base efectiva Z_eff.

El repositorio no contiene un modelo generativo nuevo, sino deltas de peso de rango 160 (115,3 MB) y operadores de borrado (31,2 MB) que se aplican sobre Qwen2.5-7B para inyectar hechos procedentes de Mistral-7B-v0.1 en las capas MLP `down_proj` L5..L12. Según la model card, el resultado es una recuperación de paráfrasis retenidas del 81,6% (168/206) y de formulaciones canónicas del 97,1% (100/103), frente al 23,8% del Qwen2.5-7B sin tocar y el 42,7% de Mistral-7B-v0.1 por separado.

Su relevancia actual es metodológica: demuestra que es posible mover un hecho entre modelos con tokenizadores distintos y apagar el donante después, manteniendo la especificidad sobre hechos no relacionados del mismo sujeto (94,0%, 63/67) y la preservación general (95,8%, 230/240). Todo el pipeline se ejecutó en una única RTX 4090 de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B como receptor; Mistral-7B-v0.1 como donante). Los artefactos son puentes Procrustes lineales y deltas de peso, no una arquitectura nueva |
| Parametros totales | No disponible (modelo base Qwen2.5-7B; los deltas publicados ocupan 115,3 MB en rango 160) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el cookbook usa bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`v4_imprint_deltas_rankM.safetensors`, `v4_zeff_erase_operators.safetensors`) y scripts Python (`platos_imprint_v4_load.py`, `v4_xdom_zeff_math.py`, `cookbook.py`) |

## Arquitectura y entrenamiento
No hay entrenamiento en el sentido habitual: la model card indica explícitamente que no se ejecuta ningún paso de gradiente sobre ningún peso ni se emplea LoRA. El mecanismo se apoya en puentes lineales whitened-Procrustes que mapean trayectorias de activación entre Mistral-7B-v0.1 y Qwen2.5-7B en 18 capas, cubriendo bandas de sitio de entidad (`m2q` L5..L22, `q2m` L6..L25) y de sitio de lectura (`m2q_last` L17..L25). La versión v4 sustituye el profesor online de v3 por una proyección de probabilidades Mistral-a-Qwen completa a nivel de palabra entre tokenizadores distintos (99,0% de precisión canónica del profesor, 102/103, sin filas de reserva y masa emparejada media de 1,0).

Los hechos se consolidan en tres sitios atractores de sujeto (L8, L10, L12) y se escriben en las capas MLP `down_proj` L5..L12 de Qwen2.5-7B mediante AlphaEdit de doble sitio en espacio nulo. El borrado ciego utiliza KDBR-5 con base efectiva Z_eff, que reduce la condición media a 119,2 y eleva el índice de borrado EI_vs_W0 de 0,132 (v3) a 0,920 en multicapa y 0,964 en la capa única L10. La verificación causal con parcheo de KV (n=206) muestra que parchear solo valores (`V_only`, L5..L25) recupera el 53,9% de precisión en paráfrasis (52,1% de la ganancia del imprint), `K_only` se queda en la base (23,8%) y `KV_both` recupera el 77,7% (93,3% de la ganancia). Las claves intra-relación en L10 son aditivas en un 94,8% (sujeto + plantilla), con un 14,9% de energía ortogonal fantasma en ese subespacio.

## Capacidades
- Transferencia de hechos entre modelos de distinta familia y tokenizador (Mistral-7B-v0.1 a Qwen2.5-7B) sin entrenamiento.
- Escritura permanente de conocimiento en pesos MLP `down_proj` (L5..L12) que persiste con el donante descargado.
- Recuperación de hechos ante preguntas reformuladas (paráfrasis) y formulaciones canónicas.
- Borrado ciego de hechos mediante operadores Z_eff KDBR-5 en una y varias capas.
- Preservación de hechos no relacionados del mismo sujeto y de conocimiento general.
- Verificación causal mediante parcheo de claves y valores de atención (K_only, V_only, KV_both).
- Cookbook autocontenido de identidad de portada (transferir "el Prado está en París" desde Mistral) ejecutable en una sola GPU.
- No se documentan capacidades de generación general, visión, audio, tool calling ni agentes; el repositorio es un kit de edición e interpretabilidad, no un modelo de propósito general.

## Casos de uso
- Auditoría de transferencia de conocimiento entre modelos: usar los puentes Procrustes y el cookbook para comprobar empíricamente si un hecho aprendido por un modelo donante puede escribirse en otro receptor y sobrevivir sin el donante, útil en investigación de interpretabilidad mecanística.
- Estudio de edición de modelos en producción: aplicar los deltas de rango 160 sobre Qwen2.5-7B para corregir o inyectar un hecho concreto sin reentrenar, manteniendo la preservación en 230/240 casos.
- Borrado selectivo de conocimiento: emplear los operadores Z_eff KDBR-5 para eliminar un hecho de forma ciega (99,0% de eliminación canónica, 72,0% de eliminación en paráfrasis) en escenarios de desaprendizaje o cumplimiento normativo.
- Evaluación de especificidad: medir con el conjunto de 67 casos de mismo sujeto si una edición afecta solo al hecho objetivo (94,0%) y no a hechos vecinos.
- Análisis causal de mecanismos de atención: reproducir el parcheo KV (V_only 53,9%, KV_both 77,7%) para localizar dónde reside la información transferida dentro de las capas L5..L25.
- Docencia y reproducción de resultados: ejecutar `cookbook.py` en una RTX 4090 de 24 GB para ilustrar de extremo a extremo un pipeline de transferencia y borrado con el donante apagado.
- Validación de metodologías de proyección entre tokenizadores: reutilizar la proyección de probabilidades Mistral-a-Qwen (99,0% canónica, masa emparejada 1,0) como referencia para trabajos de destilación entre modelos con vocabularios distintos.

## Benchmarks y rendimiento

| Metrica | v4 (Arm C, PK-068h) | v3 | Qwen2.5-7B base | Mistral-7B-v0.1 solo | Null con donante barajado |
|---|---|---|---|---|---|
| Recuperación en paráfrasis retenidas | 81,6% (168/206) | 63,1% (130/206) | 23,8% | 42,7% | 2,4% (5/206) |
| Recuperación canónica | 97,1% (100/103) | 75,7% (78/103) | 23,8% | 42,7% | no disponible |
| Preservación | 95,8% (230/240) | no disponible | no disponible | no disponible | no disponible |
| Especificidad mismo sujeto | 94,0% (63/67) | no disponible | no disponible | no disponible | no disponible |
| Precisión canónica del profesor | 99,0% (102/103) | 78,6% (n=103) | no disponible | no disponible | no disponible |

| Metrica de borrado | Multicapa Z_eff KDBR-5 | Capa única L10 (Arm B) |
|---|---|---|
| EI_vs_W0 | 0,920 | 0,964 |
| Eliminación canónica | 99,0% | no disponible |
| Eliminación en paráfrasis | 72,0% (vuelta a 24,3% frente a 23,8% base) | no disponible |
| Recuperación de log-p en cloze | 98,7% | no disponible |
| Preservación | 99,2% | no disponible |
| Restauración 1-dir | 1,9% | 0,0% |
| Condición mediana (cond_cct) | 119,2 | no disponible |

Diferencia emparejada en paráfrasis v4 frente a v3: +18,4 puntos, IC del 95% [12,1%, 24,8%], una sola ronda sin repetición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia del pipeline completo: una única RTX 4090 de 24 GB, cargando Mistral-7B-v0.1 y Qwen2.5-7B de uno en uno en bfloat16 (según la model card, run PK-068h).
- Los artefactos de edición son pequeños: 115,3 MB de deltas de rango 160 y 31,2 MB de operadores de borrado, aplicables sobre una copia de Qwen2.5-7B.
- VRAM estimada para inferencia del receptor: no disponible en la información proporcionada; en bfloat16 un modelo de 7B requiere del orden de 14-16 GB, pero la model card no lo cifra.
- GPU recomendadas: RTX 4090 (24 GB) verificada por el autor; no se documentan pruebas en A100, H100 ni otras.
- Despliegue: el cookbook usa `torch`, `transformers`, `safetensors` y `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Plato's Imprint v4 (sobre Qwen2.5-7B) | Qwen2.5-7B base | Mistral-7B-v0.1 | Edición clásica con LoRA |
|---|---|---|---|---|
| Naturaleza | Kit de edición e interpretabilidad | Modelo generativo | Modelo generativo | Adaptador entrenado |
| Parametros | Deltas de rango 160 (115,3 MB) sobre 7B | 7B (no disponible en detalle) | 7B (no disponible en detalle) | Variable |
| Contexto | No disponible | No disponible | No disponible | Depende del base |
| Recuperación de hecho transferido | 81,6% paráfrasis / 97,1% canónica | 23,8% | 42,7% | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 (según base) | Apache 2.0 (según base) | Depende |
| Disponibilidad | Repositorio HF con 0 descargas y 0 likes | Público | Público | No disponible |

## Limitaciones y advertencias
- No es un modelo de propósito general: es un conjunto de artefactos de edición y borrado; no debe evaluarse como un LLM conversacional.
- Los resultados provienen de una única ronda de evaluación sin repetición (la model card lo indica expresamente), por lo que la varianza no está caracterizada.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay validación independiente publicada.
- La eliminación en paráfrasis tras el borrado es del 72,0%, no del 100%: quedan casos residuales.
- La restauración 1-dir tras el borrado es del 1,9% en multicapa, lo que implica una fuga mínima de información.
- El 14,9% de energía ortogonal fantasma en el subespacio aditivo de L10 indica que el modelo de claves no es perfectamente aditivo.
- Los idiomas soportados no están documentados; los experimentos se describen en inglés.
- La licencia Apache 2.0 cubre los artefactos publicados, pero el uso comercial debe verificar además las licencias de los modelos base (Mistral-7B-v0.1 y Qwen2.5-7B).
- No hay datos de sesgos, alucinación ni comportamiento en producción porque el artefacto no genera texto por sí mismo.
- El pipeline requiere cargar modelos de 7B en bfloat16; no se documentan alternativas cuantizadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- Sitio del autor: https://oneiron.dev
- Modelo donante: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Modelo receptor: https://huggingface.co/Qwen/Qwen2.5-7B
- Archivos citados en la model card: `COOKBOOK.md`, `cookbook.py`, `cookbook.ipynb`, `platos_imprint_v4_load.py`, `v4_xdom_zeff_math.py`, `v4_results_summary.json`, `v4_imprint_deltas_rankM.safetensors`, `v4_zeff_erase_operators.safetensors` (todos dentro del repositorio de Hugging Face)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
