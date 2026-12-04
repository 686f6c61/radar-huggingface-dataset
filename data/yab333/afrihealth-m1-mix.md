# yab333/afrihealth-m1-mix

## Resumen

afrihealth-m1-mix es un adaptador LoRA (PEFT) para el modelo base qvac/TranslatePsy-AfriSLM-2B, un LLM de aproximadamente 2.230 millones de parametros derivado de Qwen3.5-2B. Lo desarrolla Yabsera Yemanberhan y esta especializado en traduccion automatica del ingles a cinco lenguas africanas (amharico, hausa, suajili, yoruba y zulu) en el dominio sanitario. Se enmarca en el proyecto de investigacion "M1" sobre traduccion de bajo coste computacional y consciente de la seguridad para documentos de salud.

El adaptador se entrena sobre el dominio de salud del corpus AFRIDOC-MT (Masakhane) y, segun el autor, iguala a nivel de frase el mejor resultado publicado (NLLB-200 1.3B afinado) en el conjunto de test de salud, ademas de preservar numeros y unidades de forma mas fiable que el modelo base y que NLLB. Con solo 16,8 millones de parametros entrenables (0,75 % del total) y un entrenamiento de unas 5 horas en una A100, es un ejemplo de ajuste eficiente para lenguas de bajos recursos.

Es relevante ahora porque demuestra que un LLM de ~2B con un adaptador ligero puede competir con modelos de traduccion dedicados mas grandes en un dominio critico como la salud, donde los errores (dosis, farmacos, negaciones) tienen consecuencias graves. La licencia del adaptador es Apache-2.0, aunque el autor advierte de que deben revisarse los terminos del corpus AFRIDOC-MT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B) con adaptador LoRA sobre todas las capas lineales del modelo de texto; codificador de vision congelado |
| Parametros totales | 2,23 B (modelo base); adaptador LoRA de 16,8 M parametros entrenables (0,75 %) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de entrenamiento, prompt incluido); entrenado con frases y pasajes de 5 frases |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de transformers/PEFT, no especificadas) |
| Idiomas soportados | en (origen), am, ha, sw, yo, zu (destino) |
| Licencia | apache-2.0 (adaptador y modelo base); revisar terminos de los datos AFRIDOC-MT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con el modelo base para inferencia |

## Arquitectura y entrenamiento

El adaptador se aplica sobre qvac/TranslatePsy-AfriSLM-2B, cargado con AutoModelForMultimodalLM y usado en modo solo texto. La LoRA tiene rango 16, alpha 32, dropout 0,05 y bias none, y se inserta en todas las capas lineales del modelo de texto, dejando congelado el codificador de vision. El entrenamiento es un ajuste supervisado sobre el prompt en formato chat, con la perdida calculada unicamente sobre la traduccion y el token de fin de turno (los tokens del prompt estan enmascarados). Se usa decodificacion greedy y thinking desactivado.

Los datos proceden del dominio de salud de AFRIDOC-MT (split de entrenamiento): 35.199 pares de frases (config health) y 7.530 fragmentos de cinco frases (doc_health_5), mezclados y barajados, en total 42.729 ejemplos (unos 8.500 por idioma). La limpieza incluye normalizacion Unicode NFC, eliminacion de caracteres de control y de ancho cero, normalizacion de espacios y descarte de pares vacios, identicos o de mas de 2.048 tokens. La validacion usa el split de validacion de AFRIDOC-MT (frases y fragmentos) para seleccion de checkpoint mediante chrF++ sobre un subconjunto fijo de 300 frases; el test no se usa ni para entrenar ni para seleccionar.

Hiperparametros: AdamW con LR 1e-4, schedule coseno, 3 % de warmup, batch efectivo de 64 (4 por dispositivo x 16 de acumulacion), 2 epocas (~1.336 pasos), precision bf16 con activation checkpointing y batching agrupado por longitud. El entrenamiento completo se realizo en 1 GPU NVIDIA A100 de 80 GB en aproximadamente 5 horas.

## Capacidades

- Traduccion automatica del ingles a amharico, hausa, suajili, yoruba y zulu con un unico adaptador multilingue.
- Traduccion de frases sueltas y de pasajes de hasta cinco frases (hasta 2.048 tokens con el prompt).
- Dominio sanitario: informacion de salud publica y documentos medicos.
- Preservacion de numeros y unidades mas fiable que el modelo base y que NLLB, segun el autor.
- Salida controlada: produce solo la traduccion, sin explicaciones ni comentarios, segun el prompt de sistema.
- Soporte de decodificacion greedy determinista; thinking desactivado en el formato de prompt de entrenamiento.
- Capacidad multimodal del modelo base no utilizada (codificador de vision congelado y modo solo texto).
- No se documentan tool calling, function calling ni razonamiento multi-paso en el adaptador.

## Casos de uso

- Traduccion de materiales de salud publica: el adaptador traduce folletos y guias del ingles a las cinco lenguas con contexto de hasta cinco frases, adecuado para campanas de prevencion en comunidades.
- Localizacion de prospectos e instrucciones de medicamentos: su capacidad de preservar numeros y unidades lo hace util para trasladar dosis y pautas, siempre con revision humana.
- Atencion al paciente multilingue: traduccion de mensajes y preguntas frecuentes en entornos clinicos donde el personal no domina la lengua local.
- Generacion de contenido para ONG y agencias sanitarias: traduccion por lotes de documentos de formacion y protocolos a hausa, suajili, yoruba, zulu o amharico.
- Investigacion en traduccion de bajos recursos: el adaptador sirve como linea base reproducible (LoRA sobre LLM de ~2B) para comparar con NLLB y otros sistemas.
- Preprocesado de corpus multilingues: traduccion de frases y fragmentos para construir o ampliar conjuntos de datos sanitarios en lenguas africanas.
- Despliegue de bajo coste: al requerir solo un adaptador de 16,8 M de parametros sobre un modelo de ~2B, puede ejecutarse en una sola GPU y fusionarse para inferencia rapida.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El autor afirma que el sistema iguala a nivel de frase el mejor resultado publicado (NLLB-200 1.3B afinado) en el conjunto de test de salud de AFRIDOC-MT (61 documentos, 1.982 frases por idioma, ingles a lengua africana) y que preserva numeros y unidades mejor que el modelo base y NLLB, pero no se incluyen cifras de chrF, chrF++ ni BLEU en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo base de 2,23 B en bf16 ocupa aproximadamente 4,5 GB de pesos; con el adaptador fusionado y overhead de inferencia, se estima un uso de 6-8 GB en bf16 (estimacion, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA A100 de 80 GB (unas 5 horas); para inferencia basta una GPU con 8-12 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, usando bf16 o cuantizacion del modelo base.
- Opciones de despliegue: transformers + PEFT (merge_and_unload para acelerar la generacion); el autor no documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor recomienda greedy decoding y max_new_tokens de ~512 para frases en amharico y ~320 para el resto (el tokenizador necesita unas 3 veces mas tokens por palabra en amharico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afrihealth-m1-mix (este) | 2,23 B + LoRA 16,8 M | 2.048 tokens | Traduccion EN→5 lenguas africanas, dominio salud | apache-2.0 | Hugging Face (adaptador PEFT) |
| NLLB-200 1.3B (referencia citada) | 1,3 B | no disponible en la informacion | Traduccion multilingue general | no disponible en la informacion | Publico |
| qvac/TranslatePsy-AfriSLM-2B (base) | 2,23 B | no disponible en la informacion | LLM base multimodal usado solo texto | apache-2.0 | Hugging Face |

El autor situa este adaptador a la par del NLLB-200 1.3B afinado en el test de salud de AFRIDOC-MT a nivel de frase, con mejor preservacion de numeros y unidades. No se dispone de cifras detalladas de la comparativa en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico sin supervision: la traduccion automatica de contenido medico puede contener errores que causen dano (farmaco, dosis, negacion o enfermedad equivocados). Las salidas deben revisarse por un lector bilingue cualificado antes de llegar a pacientes.
- Riesgo de alucinacion y de errores de fidelidad en textos medicos, especialmente en negaciones y terminos tecnicos.
- Contexto limitado: entrenado con frases y pasajes de hasta cinco frases (2.048 tokens); para documentos largos hay que traducir frase a frase o en fragmentos cortos.
- Requiere el formato de prompt exacto de entrenamiento (incluido el punto final tras el texto origen) y thinking desactivado; desviarse de el degrada la calidad.
- Tokenizacion ineficiente en amharico (aproximadamente 3 veces mas tokens por palabra), lo que aumenta coste y latencia.
- Licencia: el adaptador es Apache-2.0, pero deben revisarse los terminos del corpus AFRIDOC-MT antes de un uso comercial o de redistribucion de datos.
- Solo direccion ingles a lenguas africanas; no se documenta traduccion inversa ni otros pares.
- Proyecto de investigacion con pocas descargas (29) y sin likes; no hay evidencia de uso en produccion ni benchmarks publicados con cifras.
- No se documentan sesgos especificos, pero al entrenar sobre un corpus sanitario concreto puede heredar sesgos de dominio y de registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yab333/afrihealth-m1-mix
- Modelo base: https://huggingface.co/qvac/TranslatePsy-AfriSLM-2B
- Dataset AFRIDOC-MT: https://huggingface.co/datasets/masakhane/AfriDocMT
- Codigo del proyecto: https://github.com/Yabsera-Haile/Afri-Health-MT
- Paper AFRIDOC-MT (arXiv 2501.06374): https://arxiv.org/abs/2501.06374
- Referencia arXiv 2608.18655: https://arxiv.org/abs/2608.18655
