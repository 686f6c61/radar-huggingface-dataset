# The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a050

## Resumen

`jais-3-7b-dz-sft-cpt-merge-body-a050` es un modelo de lenguaje de 9.000 millones de parametros derivado de `inception42/Jais-3-7B` mediante un merge en el espacio de pesos. El autor, The-Overfitter, combina el checkpoint `main` (ya afinado con SFT, con capacidades de chat, razonamiento y tool calling) con el delta de un continued pretraining (CPT) en darija argelina, aplicando la formula θ = main + α · (CPT − Cooldown) con α = 0,5 y alcance `body`.

El objetivo es inyectar competencia en arabe dialectal argelino (darija) y arabizi sin perder las capacidades conversacionales y de invocacion de herramientas del modelo base. La fusion deja intactos los embeddings y la `lm_head`, y solo mezcla el resto de tensores, redondeando el delta a bf16 antes de escalarlo.

Es relevante porque los modelos arabes de proposito general suelen tener un rendimiento pobre en darija, un dialecto con poca representacion en corpus escritos. El modelo es de investigacion, con evidencia limitada y sin evaluaciones formales de calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Jais-3, `k2_horizon`, requiere `trust_remote_code`) |
| Parametros totales | 8.999.178.240 (~9,0 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | arabe (ar), frances (fr), ingles (en); con foco adicional en darija argelina y arabizi |
| Licencia | other (uso solo de investigacion; el autor no ha verificado la licencia de derivados de Jais-3) |
| Formato de pesos | safetensors (repo de 18,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Jais-3-7B: un transformer decoder-only de la familia Jais-3, con codigo personalizado (`k2_horizon`) que exige `trust_remote_code=True` en `transformers`. No es un modelo MoE: los 9.000 millones de parametros son densos.

El entrenamiento no es desde cero, sino una composicion de tres piezas. Por un lado, el checkpoint `main` de `inception42/Jais-3-7B`, que aporta el comportamiento de chat, razonamiento y tool calling de Jais-3. Por otro, un checkpoint de continued pretraining en darija argelina (`The-Overfitter/jais-3-7b-dz-cpt`) y el checkpoint `Cooldown` del que partio ese CPT. El merge aplica θ = main + α · (CPT − Cooldown) con α = 0,5, restringido al `body`: embeddings y `lm_head` quedan exactamente como en `main`, y el resto de tensores se mezcla. El delta se redondeo a bf16 antes de escalarlo y el resultado tambien a bf16.

La innovacion tecnica es precisamente el metodo de merge: extraer el delta de un CPT (CPT menos Cooldown) y sumarlo escalado al modelo SFT, de modo que se preserva el comportamiento conversacional mientras se introduce el dominio dialectal. El autor advierte que α ≥ 0,7 empieza a degradar el ingles y el tool calling, y que α = 1 rompe las llamadas a herramientas, por lo que no conviene extrapolar fuera del rango probado.

## Capacidades

- Generacion de texto conversacional en arabe estandar moderno (MSA), darija argelina, arabizi, frances e ingles.
- Razonamiento y modo de esfuerzo de razonamiento configurable mediante `reasoning_effort`, segun la recomendacion de Jais-3.
- Tool calling / function calling heredado del checkpoint `main`; en la comprobacion de 34 prompts las decisiones de llamada fueron iguales o ligeramente mejores que en `main`.
- Conversaciones multi-turno con plantilla de chat de Jais-3 (el autor recomienda usar plantilla propia de sistema, porque la por defecto afirma ser Jais 3).
- Capacidad de seguir instrucciones de seguridad basicas: en la prueba cualitativa se mantuvieron consejos de atencion urgente.
- No se documentan capacidades de vision, audio ni agentes multi-paso complejos.

## Casos de uso

- Atencion al cliente en darija argelina: el modelo puede gestionar conversaciones multi-turno en dialecto argelino y arabizi, un nicho poco cubierto por modelos arabes generalistas, manteniendo el frances y el arabe estandar como idiomas de respaldo.
- Asistentes conversacionales para el mercado argelino: integracion en chatbots de banca, telecomunicaciones o comercio electronico donde el usuario escribe en darija mezclada con frances, con temperatura baja (0,2) y top_p 0,95 para respuestas estables.
- Experimentacion academica en adaptacion dialectal: sirve como caso de estudio reproducible de merge en espacio de pesos (CPT − Cooldown) para investigadores que quieran replicar la tecnica en otros dialectos o dominios.
- Evaluacion de tecnicas de merge: el repo documenta el rango de α probado y los fallos observados (degradacion de ingles y tool calling con α ≥ 0,7), lo que lo convierte en referencia practica para calibrar merges.
- Prototipado de pipelines con tool calling en contextos arabofonos: al conservar las decisiones de llamada a herramientas de `main`, puede usarse en pruebas de integracion de agentes que operen en arabe o frances.
- Generacion de texto y resumenes en contexto norteafricano: tareas de redaccion o parafraseo en darija y frances para contenidos locales, siempre con revision humana por el riesgo de alucinacion.
- Investigacion sobre seguridad y sesgos en dialectos: el modelo permite estudiar como un CPT dialectal afecta a comportamientos de seguridad y a la calidad en MSA e ingles.

## Benchmarks y rendimiento

El autor solo publica una evaluacion de cribado (screening), no benchmarks estandar. La tabla recoge la perdida de validacion en texto crudo frente a `main` (nats/token; valores negativos indican mejora), medida en conjuntos pequenos en distribucion:

| Conjunto | Delta de perdida vs `main` (nats/token) |
|---|---|
| Darija | −1,44 / −0,64 |
| Med_ar (arabe medico) | −0,78 |
| Ingles (en) | +0,033 |
| Frances (fr) | −0,082 |
| MSA | −0,68 |

Ademas, se realizo una comprobacion de generacion con 34 prompts (darija, arabizi, frances, ingles, MSA, seguridad y tool calling) con heuristicas: sin salidas basura, decisiones de tool calling iguales o ligeramente mejores que `main` y consejos de atencion urgente preservados. El autor indica explicitamente que no se han hecho benchmarks MCQ para el modelo fusionado, ni generaciones con `reasoning_effort` en "high", ni evaluacion humana o con juez de la calidad de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se necesitan del orden de 20-24 GB para contexto corto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para bf16 sin cuantizar; en consumer, RTX 4090 (24 GB) puede cargar el modelo en bf16 con margen justo para contexto moderado.
- Cabe en GPU consumer de 24 GB (RTX 3090/4090) en bf16 con contexto limitado; en GPUs de 16 GB o menos haria falta cuantizacion, no documentada por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico metodo documentado por el autor). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, y el codigo personalizado `k2_horizon` puede complicar su conversion a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Parametros de muestreo recomendados por el autor: temperatura 0,2, top_p 0,95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jais-3-7b-dz-sft-cpt-merge-body-a050 | ~9,0 B | no disponible | ar, fr, en (+ darija) | other (solo investigacion) | Merge CPT en darija sobre Jais-3-7B SFT; evidencia limitada |
| inception42/Jais-3-7B (base) | ~9,0 B | no disponible | ar, fr, en | other (Jais-3) | Modelo base SFT con chat, razonamiento y tool calling; sin foco en darija |
| The-Overfitter/jais-3-7b-dz-cpt | no disponible | no disponible | ar, fr, en (+ darija) | other | Checkpoint de continued pretraining en darija; no es un modelo de chat |
| Otros modelos arabes de ~7-9 B | no disponible | no disponible | ar, en | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado comparativas con benchmarks estandar frente a alternativas, por lo que la comparacion se limita a parametros, licencia y proposito.

## Limitaciones y advertencias

- Evidencia muy limitada: solo hay perdida de validacion en conjuntos pequenos y una comprobacion heuristica de 34 prompts; no hay benchmarks MCQ, ni evaluacion humana o con juez, ni generaciones con `reasoning_effort` alto.
- Riesgo de alucinacion: como cualquier modelo de ~9 B, puede generar informacion incorrecta; el autor advierte que no es un dispositivo medico y que las salidas no sustituyen el consejo de un profesional sanitario.
- Rango de merge acotado: α ≥ 0,7 degrada el ingles y el tool calling, y α = 1 rompe las llamadas a herramientas; no debe extrapolarse fuera del rango probado.
- Licencia sin verificar: la licencia de derivados de Jais-3 no ha sido comprobada por el autor y parte de los datos de entrenamiento son CC-BY-NC, por lo que debe tratarse como no comercial y revisar la licencia del modelo base antes de redistribuir.
- Uso restringido a investigacion segun la model card.
- Plantilla de chat: la plantilla por defecto afirma ser Jais 3; se recomienda usar una plantilla de sistema propia.
- Dependencia de codigo personalizado (`trust_remote_code=True`, `k2_horizon`), lo que anade superficie de riesgo y dificulta el despliegue en servidores de inferencia estandar.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo con garantias.
- Idiomas: el foco dialectal es la darija argelina; el rendimiento en otros dialectos arabes no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a050
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Repo del continued pretraining en darija: https://huggingface.co/The-Overfitter/jais-3-7b-dz-cpt
