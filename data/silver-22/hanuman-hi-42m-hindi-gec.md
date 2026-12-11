# silver-22/hanuman-hi-42m-hindi-gec

## Resumen

hanuman-hi-42m-hindi-gec es un ajuste fino completo del modelo base hindi `ashishpatel26/hanuman-hi-42m`, un transformer causal de tipo Llama con 42.082.816 parametros. Lo desarrolla el usuario de Hugging Face silver-22 y su proposito concreto es la correccion gramatical de hindi (GEC, grammatical error correction): recibe una frase con errores y devuelve la version corregida. El modelo se publica bajo licencia Apache 2.0 con pesos en fp32 y un tokenizador SentencePiece incluido aparte del formato estandar de Hugging Face.

La relevancia de esta ficha es acotada: se trata de un modelo de investigacion muy pequeno, entrenado sobre 5.255 pares de HiWikiEdits, que busca demostrar que un modelo de 42M puede adaptarse a una tarea linguistica concreta en un idioma de bajos recursos como el hindi. No es un modelo de proposito general ni compite con LLM grandes; su interes esta en el pipeline de ajuste (formato de prompt, enmascarado de perdida solo sobre la respuesta, seleccion del mejor checkpoint por validacion) y en su bajo coste de inferencia.

El contexto de la publicacion (diciembre de 2026) y la ausencia de descargas y likes indican que es un artefacto reciente y poco difundido. No se han publicado resultados de benchmarks GEC en la informacion disponible, por lo que cualquier evaluacion de calidad debe hacerse por cuenta propia con F0.5, GLEU o exact match.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (LlamaForCausalLM) |
| Parametros totales | 42.082.816 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en fp32; no se documentan variantes cuantizadas |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) y SentencePiece `spm.model` para tokenizacion |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con la arquitectura Llama, heredada del base `ashishpatel26/hanuman-hi-42m` (commit `f998d86b0d`). Se ha realizado un ajuste fino completo en fp32, sin cuantizacion ni LoRA. El prompt de entrenamiento sigue el formato `<hi>हिंदी व्याकरण सुधारें।`, seguido de la frase erronea tras `अशुद्ध:` y de la frase corregida tras `शुद्ध:`. La perdida se calcula exclusivamente sobre la frase corregida y el token de fin de secuencia, que debe ser el id 3 y no el texto literal.

Los datos de entrenamiento son 5.255 pares del split `all` de HiWikiEdits (derivados de revisiones de Wikipedia), tras deduplicacion y eliminacion de todo par que comparta frase con los splits de validacion, dev o test. La validacion usa 929 pares de HiWikiEdits valid; el split dev de IndiGEC (1.088 pares) solo se registro en logs y los splits de test nunca se tocaron. El entrenamiento uso AdamW con lr 0,0001, warm-up de 300 pasos, decaimiento coseno hasta 0,1x, batch de 16, weight decay 0,01, grad-clip 1,0 y semilla 42, con un maximo de 16.000 pasos y validacion cada 250. El proceso se detuvo por early stopping a los 1.750 pasos; el modelo de la raiz del repo es el mejor por validacion (paso 250, perdida de validacion 0,3061 frente a 1,7486 del modelo base). Se incluyen checkpoints intermedios en `checkpoints/step-XXXXX/` (pasos 1000 y 1750) y el historial completo en `logs/training_log.json`.

## Capacidades

- Correccion gramatical de hindi: recibe una frase con errores y devuelve la frase corregida, terminada en el token id 3.
- Generacion de texto causal condicionada al formato de prompt especifico del modelo.
- Normalizacion superficial de la entrada: el ejemplo de uso colapsa espacios en blanco antes de tokenizar.
- Inferencia determinista recomendada (`do_sample=False`), adecuada para una tarea de reescritura.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni audio.
- Multilingue: no; solo hindi.

## Casos de uso

- Preprocesado de corpus hindi: pasar textos de Wikipedia, foros o redes sociales por el modelo para reducir errores gramaticales antes de indexarlos en un buscador o en un sistema de recuperacion. Su tamano de 42M permite procesar lotes grandes en CPU.
- Correccion en editores de texto ligeros: integrar el modelo como servicio de reescritura en una herramienta de escritura en hindi, dado que la inferencia en fp32 cabe en cualquier GPU consumer y la latencia es baja.
- Generacion de pares sinteticos para aumentar datos GEC: usar las salidas del modelo como propuestas de correccion que luego se filtran manualmente, aprovechando el bajo coste por inferencia.
- Evaluacion de pipelines GEC: servir como linea base pequena contra la que comparar modelos mayores en la tarea de correccion de hindi, con la ventaja de que el checkpoint y el prompt estan completamente documentados.
- Filtrado de calidad en datasets: detectar frases que el modelo reescribe de forma agresiva como posible senal de error gramatical o de ruido en el corpus.
- Investigacion sobre ajuste fino en idiomas de bajos recursos: reproducir el pipeline (prompt con etiquetas, enmascarado de perdida, early stopping por validacion) con otros pares de idioma y tarea.
- Despliegue en entornos con recursos limitados: al ser un modelo de 42M en fp32 (unos 168 MB de pesos), puede ejecutarse en CPU o en GPUs de gama baja sin cuantizacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la perdida de validacion a nivel de token (0,3061 en el mejor checkpoint frente a 1,7486 del base) y advierte explicitamente de que esta metrica no es una metrica GEC; recomienda evaluar con F0.5, GLEU o exact match antes de extraer conclusiones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,2 GB para los pesos en fp32 (42M parametros x 4 bytes), mas el estado de la cache KV durante la generacion; en la practica cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso GPUs integradas; tambien funciona en CPU.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: transformers (LlamaForCausalLM) con SentencePiece cargado por separado mediante `hf_hub_download`; el repo esta marcado como compatible con text-generation-inference y endpoints, aunque el tokenizador no sigue el formato estandar de Hugging Face y requiere gestion manual del id 3 como EOS.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por frase en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silver-22/hanuman-hi-42m-hindi-gec | 42,08M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| ashishpatel26/hanuman-hi-42m (base) | 42M | no disponible | LM causal hindi | no disponible en la informacion | Hugging Face |
| Modelos GEC hindi de mayor tamano | no disponible | no disponible | GEC hindi | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de alternativas comparables en la informacion proporcionada; la unica comparacion documentada es con el modelo base, que pasa de una perdida de validacion de 1,7486 a 0,3061 tras el ajuste fino.

## Limitaciones y advertencias

- Modelo muy pequeno (42M) entrenado con solo 5.255 pares: puede corregir en exceso, pasar por alto errores o alterar el significado de la frase.
- El mejor checkpoint se selecciono sobre un unico split de validacion, lo que aumenta el riesgo de sobreajuste a ese reparto concreto.
- La perdida de validacion es cross-entropy a nivel de token y no mide calidad GEC; no debe usarse como sustituto de F0.5, GLEU o exact match.
- El tokenizador no esta en formato estandar de Hugging Face: hay que cargar `spm.model` con SentencePiece y usar el id 3 como EOS; usar el texto literal de la etiqueta de fin de secuencia produce resultados incorrectos.
- Solo soporta hindi; no hay capacidades multilingues.
- Riesgo de alucinacion y de reescrituras no solicitadas, especialmente en frases largas o con vocabulario fuera del dominio de Wikipedia.
- Los datos de entrenamiento derivan de revisiones de Wikipedia (HiWikiEdits), por lo que el estilo y los tipos de error estan sesgados hacia ese dominio y pueden no representar el hindi coloquial o dialectal.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y recomienda revisar las salidas antes de usarlas.
- No se documentan sesgos especificos ni evaluaciones de robustez; conviene auditar las salidas en el dominio de aplicacion antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/hanuman-hi-42m-hindi-gec
- Modelo base: https://huggingface.co/ashishpatel26/hanuman-hi-42m
