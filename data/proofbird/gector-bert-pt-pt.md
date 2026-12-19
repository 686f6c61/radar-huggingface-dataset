# proofbird/gector-bert-pt-pt

## Resumen

`gector-bert-pt-pt` es un modelo de correccion gramatical del portugues europeo desarrollado por Proofbird, una herramienta de asistencia a la escritura que funciona en local. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder `neuralmind/bert-base-portuguese-cased` (BERTimbau), exportado a ONNX en fp32 para ejecutarse en CPU sin GPU ni clave de API. El modelo no reescribe ni parafrasea texto: predice una etiqueta de edicion por token (mantener, borrar, sustituir, anadir, cambiar mayusculas, cambiar forma verbal, restaurar tilde) y aplica las ediciones de forma iterativa hasta cinco pasadas.

Su relevancia radica en que cubre un nicho poco atendido: la correccion gramatical automatica del portugues de Portugal, con reglas propias como `estar a` + infinitivo, enclisis (`Passa-me`), `facto`, `equipa`, `autocarro` y las formas de `tu`, dejando intacto el vocabulario y los usos brasileños. Al publicarse con licencia Apache 2.0 y en formato ONNX, cualquiera puede inspeccionar y ejecutar localmente exactamente el mismo modelo que usa la aplicacion Proofbird, lo que permite integrarlo en editores, correctores o pipelines de control de calidad textual sin depender de servicios en la nube.

La version actual es la 2.3.0 (run `2026-12-18-2124`), con etiqueta `v2.3.0` fijable mediante `revision="v2.3.0"`. El repositorio ocupa 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau, `bert-base-portuguese-cased`) con cabeza de etiquetado de 350 etiquetas de edicion y cabeza de deteccion de errores; esquema GECToR |
| Parametros totales | no disponible (modelo base de tipo base, tamano exacto no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX en fp32; el autor no documenta otras precisiones) |
| Idiomas soportados | Portugues (pt), con normalizacion especifica para portugues europeo |
| Licencia | Apache 2.0 (modelo base BERTimbau: MIT) |
| Formato de pesos | ONNX (fp32) |
| Libreria | onnx |
| Pipeline | token-classification |
| Tamano del repo | 1,3 GB |
| Dataset de entrenamiento | `wikimedia/wikipedia` (sintetico, 2 708 380 frases) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: sobre el encoder BERTimbau se anaden dos cabezas, una de etiquetado con 350 etiquetas de edicion y otra de deteccion de errores. En inferencia, el texto se tokeniza, se predice una edicion por token, se aplican las ediciones y se vuelve a etiquetar la frase resultante hasta un maximo de cinco iteraciones. El resultado es una correccion local y trazable: cada sugerencia incluye la posicion de caracter en el texto del usuario (`start`, `length`), el fragmento original y el reemplazo, lo que permite subrayar el error en un editor.

El entrenamiento es exclusivamente sintetico y suma 2 708 380 frases de tres fuentes, de las cuales aproximadamente 1 260 000 provienen de Wikipedia en portugues. El encoder base fue preentrenado con texto brasileño, por lo que la señal de portugues europeo procede integramente del ajuste fino con estos datos sinteticos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la innovacion principal es la propia formulacion GECToR con etiquetas de edicion especificas para fenomenos del portugues europeo (contracciones, crase, plurales en `-ão`, tildes, palabras homofonas).

## Capacidades

- Correccion de concordancia sujeto-verbo, tambien con sujeto nominal, en presente, pasado, futuro y condicional (`Os meus filhos está a brincar no parque` → `estão`).
- Correccion de la persona verbal tras pronombre (`Nós vai ao cinema` → `vamos`, `Tu vai gostar do filme` → `vais`).
- Correccion del subjuntivo futuro escrito como infinitivo (`Se eu ter tempo` → `tiver`).
- Concordancia de genero y numero en adjetivos y participios (`A casa é muito bonito` → `bonita`), y participio tras `ter` (`Ele tinha falados com ela` → `falado`).
- Correccion de articulos, cuantificadores, demostrativos y posesivos ante nombre (`Comprei uma livro` → `um`, `Muitos pessoas` → `Muitas`), numero del nombre tras ellos (`Os livro` → `livros`) y preposiciones unidas al articulo equivocado (`Ela mora no cidade` → `na`).
- Contracciones (`de o João` → `do João`, `em a cidade` → `na cidade`) y crase (`Vou a praia` → `à praia`).
- Correccion de palabras homofonas o escritas juntas o separadas (`a dez anos` → `há`, `mais ficou feliz` → `mas`, `porisso` → `por isso`).
- Tildes faltantes o sobrantes (`Ela esta cansada` → `está`, `A politica mudou` → `política`, `O juíz` → `juiz`, `uma idéia` → `ideia`).
- Plural de nombres en `-ão` (`informaçãos` → `informações`), palabras duplicadas (`O o carro avariou` → `O carro avariou`) y mayuscula inicial de frase.
- Funcionamiento sobre texto sin punto final.
- Acepta tanto la ortografia anterior al Acuerdo Ortografico de 1990 como la posterior (`acção`/`ação`, `objectivo`/`objetivo`).
- Respeta nombres repetidos (`Wagga Wagga`) y vocabulario o usos brasileños (`fato`, `ônibus`, `está estudando`).
- Salida estructurada con sugerencias localizadas (posicion, longitud, original, reemplazo).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: su ambito es exclusivamente la correccion gramatical local.

## Casos de uso

- Asistente de escritura en editores y procesadores de texto: el modelo puede ejecutarse en el dispositivo del usuario (CPU, ONNX Runtime) y devolver sugerencias con posicion y reemplazo para subrayar errores en tiempo real sin enviar texto a la nube, algo critico para documentos confidenciales.
- Correccion de articulos y publicaciones en portugues europeo: al no parafrasear y limitarse a ediciones locales, es adecuado para revisar textos periodisticos donde no se tolera reescritura estilistica; detecta concordancias, tildes, crase y contracciones.
- Control de calidad en pipelines editoriales: puede integrarse como paso previo a la publicacion para marcar errores gramaticales en lotes de frases (2,7 millones de frases de entrenamiento sintetico indican que el modelo esta pensado para volumen), filtrando solo las sugerencias con alta confianza.
- Localizacion y revision de traducciones al portugues de Portugal: el modelo corrige concordancia y preposiciones tras la traduccion automatica y deja intactos los terminos brasileños que pudieran aparecer, permitiendo distinguir errores reales de variantes validas.
- Sistemas de aprendizaje de portugues para extranjeros: las sugerencias estructuradas (`original` → `replacement` con posicion) permiten construir ejercicios interactivos que expliquen el error concreto (persona verbal, genero, tilde) sin reescribir la frase del alumno.
- Correccion en aplicaciones de mensajeria o formularios web con requisitos de privacidad o de funcionamiento sin conexion: al ser un modelo ONNX en CPU y de tamano moderado, puede embeberse en clientes web o moviles sin GPU ni API externa.
- Normalizacion ortografica en corpus historicos o mixtos: acepta tanto la grafia anterior como la posterior al Acuerdo de 1990, por lo que sirve para detectar errores reales sin marcar como incorrectas las variantes ortograficas validas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuracion documentada; el modelo se exporta en ONNX fp32 y se ejecuta en CPU. El repositorio ocupa 1,3 GB, por lo que la huella en disco y en memoria es de ese orden.
- GPU recomendadas: no se documenta ninguna; el diseno es on-device en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) podria ejecutar el modelo con ONNX Runtime, pero no es el escenario previsto.
- Cabe en GPU de consumo: si, aunque el caso de uso declarado es CPU; no se especifican requisitos minimos de RAM.
- Opciones de despliegue: ONNX Runtime (documentado en `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El modelo aplica hasta cinco pasadas de etiquetado por frase, lo que condiciona el coste por correccion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-pt-pt` | no disponible (base BERT) | no disponible | GECToR sobre BERTimbau, ONNX CPU, portugues europeo | Apache 2.0 | Hugging Face, version `v2.3.0` |
| `proofbird/gector-bert-pt-br` | no disponible | no disponible | GECToR equivalente para portugues de Brasil | no disponible | Hugging Face (enlazado en la model card) |
| `neuralmind/bert-base-portuguese-cased` | base BERT (tamano exacto no indicado) | no disponible | Encoder BERT preentrenado en portugues; no es un corrector por si mismo | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Solo propone ediciones locales: nunca parafrasea ni reescribe, por lo que no corrige problemas de estilo, coherencia discursiva ni frases mal construidas que requieran reordenacion.
- Entrenado exclusivamente con datos sinteticos (2 708 380 frases), lo que puede introducir sesgos hacia los patrones de error generados y no cubrir fenomenos poco frecuentes en el corpus.
- El encoder base se preentreno con texto brasileño; la cobertura del portugues europeo depende del ajuste fino, y el modelo esta disenado para no alterar usos brasileños, de modo que no es un corrector de portugues de Brasil (existe un modelo hermano `gector-bert-pt-br`).
- Riesgo de falsos positivos en variantes validas: aunque acepta grafias anteriores y posteriores al Acuerdo de 1990 y nombres repetidos, no hay datos publicados de precision o recall que cuantifiquen ese riesgo.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el modelo base BERTimbau tiene licencia MIT, que debe respetarse en la redistribucion.
- Requiere fijar la revision (`revision="v2.3.0"`) si se quiere reproducir exactamente lo que descarga la aplicacion, ya que las versiones anteriores permanecen disponibles bajo otras etiquetas.
- No dispone de soporte multilingue, tool calling, agentes ni capacidades multimodales; su uso en produccion debe limitarse a correccion gramatical en portugues.
- El repositorio ocupa 1,3 GB y la ejecucion itera hasta cinco pasadas por frase, lo que puede afectar al rendimiento en lotes grandes; no se publican cifras de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-pt
- Version fijada v2.3.0: https://huggingface.co/proofbird/gector-bert-pt-pt/tree/v2.3.0
- Modelo hermano para portugues de Brasil: https://huggingface.co/proofbird/gector-bert-pt-br
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Aplicacion Proofbird: https://proofbird.app
- Notebook de inicio rapido: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.ipynb
- Script de inicio rapido: https://huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.py
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
