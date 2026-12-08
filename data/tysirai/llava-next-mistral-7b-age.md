# tysirai/LLaVA-NeXT-Mistral-7B-Age

## Resumen

LLaVA-NeXT-Mistral-7B-Age es un modelo alojado (hosted) publicado por el usuario tysirai en Hugging Face, orientado a una tarea muy concreta de vision-lenguaje: la estimacion de edad a partir de un recorte de rostro alineado. No se trata de un modelo entrenado desde cero, sino de un envoltorio de inferencia zero-shot sobre los pesos originales de llava-hf/llava-v1.6-mistral-7b-hf (commit 2424fdd47412), que se cargan desde su repositorio de origen y no se copian en este repositorio.

El modelo expone una interfaz tipada con una entrada (`images`, de tipo `face`) y dos salidas: `age:years`, un tensor con la edad estimada en anos, y `text:clean`, un tensor booleano que indica si la respuesta textual del modelo es limpia. Internamente aplica un prompt fijo (age_integer_v1), decodificacion greedy, un maximo de 8 tokens nuevos y pesos en bfloat16; la edad se extrae como el primer entero de la respuesta y las respuestas sin numero se contabilizan como fallo.

Su relevancia es acotada pero util como ejemplo de empaquetado reproducible de un VLM open source para una tarea downstream especifica, con licencia Apache-2.0 tanto en codigo como en pesos. El repositorio aparece vacio (0.0 GB) y sin descargas ni likes en el momento de la consulta, lo que sugiere un artefacto recien publicado o de uso interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en LLaVA-NeXT con backbone Mistral-7B (envoltorio hosted sobre llava-hf/llava-v1.6-mistral-7b-hf) |
| Parametros totales | 7B (heredados del modelo base; no se especifica el recuento exacto en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; la model card indica pesos en bfloat16 para la inferencia de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (los pesos no se copian: se cargan del repositorio llava-hf/llava-v1.6-mistral-7b-hf en el commit 2424fdd47412) |

## Arquitectura y entrenamiento

El modelo no entrena pesos nuevos: es un grafo de inferencia que carga los pesos de LLaVA-NeXT Mistral 7B desde su repositorio de origen y los aplica en modo zero-shot a la tarea de estimacion de edad. La arquitectura subyacente es la de LLaVA-NeXT, un VLM que combina un codificador visual con un modelo de lenguaje Mistral-7B y que fue presentado por Liu et al. en 2024 (blog de LLaVA-NeXT sobre razonamiento mejorado, OCR y conocimiento del mundo).

El pipeline de este envoltorio es determinista y minimalista: se parte de un recorte de rostro alineado segun el prefijo del protocolo, se aplica el prompt age_integer_v1, se decodifica con greedy, un maximo de 8 tokens nuevos y precision bfloat16, y se extrae el primer entero de la respuesta como edad. No hay datos de entrenamiento propios ni proceso de RLHF/DPO documentado; la model card declara explicitamente que los datos de entrenamiento estan undisclosed. La innovacion aqui es de empaquetado (interfaz tipada, salidas de fidelidad con tolerancias atol=0 y rtol=0 sobre `age:years`) mas que de modelado.

## Capacidades

- Estimacion de edad a partir de un recorte de rostro alineado, devolviendo un valor numerico en anos (`age:years`).
- Salida booleana de limpieza textual (`text:clean`) que indica si la respuesta del VLM es valida.
- Inferencia zero-shot sobre un VLM multimodal con backbone Mistral-7B (capacidades heredadas del modelo base LLaVA-NeXT, no documentadas especificamente para este envoltorio).
- Ejecucion determinista con decodificacion greedy y limite estricto de 8 tokens nuevos.
- Manejo explicito de fallos: las respuestas sin numero se cuentan como fallo y no se puntuan.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision general, audio ni modo thinking.

## Casos de uso

- Moderacion y verificacion de edad en plataformas: el modelo puede clasificar un rostro alineado y devolver una edad estimada para activar flujos de verificacion adicionales, gracias a su interfaz tipada y salida numerica directa.
- Analitica demografica agregada: procesar lotes de recortes faciales (`images` como tensor por lote) para estimar la distribucion de edades en un conjunto de imagenes, con la salida `age:years` lista para agregacion.
- Control de calidad de pipelines de vision: usar `text:clean` como senal de validez de la respuesta del VLM para descartar inferencias mal formadas antes de downstream.
- Pruebas de regresion de modelos VLM: el contrato de fidelidad (atol=0, rtol=0 sobre `age:years`) permite usarlo como referencia determinista en tests de integracion de sistemas multimodales.
- Prototipado rapido de tareas face/age: al cargar los pesos desde llava-hf sin copiarlos, sirve para validar una hipotesis de producto (estimacion de edad zero-shot) sin entrenar nada.
- Investigacion sobre robustez de VLMs: comparar la respuesta del modelo en distintos dispositivos o versiones de libreria, dado que la model card advierte que un VLM puede responder de forma distinta fuera de CUDA o con otra version.
- Educacion y demos de empaquetado: ejemplo de como envolver un VLM open source con una interfaz tipada y metadatos de licencia y linaje reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es el conjunto de fidelidad (`fidelity`), con tolerancias atol=0 y rtol=0 para la salida `age:years`, generado en CUDA sobre rostros dibujados; no se aportan valores de error (MAE, exactitud) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del backbone (7B) y el uso de bfloat16, la inferencia de referencia requiere una GPU con memoria suficiente para pesos en bf16 mas el codificador visual y el overhead de activaciones.
- GPU recomendadas: no especificadas en la informacion disponible; la model card solo indica que la fidelidad se genero en CUDA. Por el perfil del modelo base, son razonables GPU de datacenter (A100, H100) o consumer de gama alta, pero no se confirma.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-Age@v1")`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este envoltorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-Age | 7B (heredados) | no disponible | face/age/real (zero-shot) | Apache-2.0 | Hugging Face (hosted, 0 descargas) |
| llava-hf/llava-v1.6-mistral-7b-hf | 7B | no disponible en la informacion | VLM general | Apache-2.0 | Hugging Face (modelo base) |
| LLaVA-NeXT (familia, Liu et al.) | variable | no disponible en la informacion | VLM general | segun variante | blog y repositorios del proyecto |

La comparacion con alternativas especificas de estimacion de edad no esta disponible en la informacion proporcionada; el unico comparable directo documentado es el modelo base del que hereda los pesos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser zero-shot sobre un VLM general, es esperable que herede sesgos del modelo base, pero no se cuantifican.
- Riesgo de alucinacion: la model card contempla explicitamente respuestas sin numero, que se cuentan como fallo y no se puntuan; esto indica que el modelo puede no producir una edad valida.
- Limitaciones de contexto e idioma: no disponibles; el prompt es fijo (age_integer_v1) y la decodificacion esta limitada a 8 tokens nuevos, lo que restringe la expresividad de la respuesta.
- Restricciones de licencia: codigo y pesos son Apache-2.0, pero los datos de entrenamiento estan undisclosed, lo que puede afectar a auditorias de procedencia.
- Caveat de reproducibilidad: la model card advierte que un VLM puede responder de forma distinta en otro dispositivo o version de libreria; la fidelidad solo se garantiza en CUDA con la configuracion de referencia.
- Dependencia externa: los pesos se cargan del repositorio llava-hf en un commit concreto (2424fdd47412); cambios o indisponibilidad de ese repositorio afectan al modelo.
- Entrada restringida: requiere el recorte de rostro alineado del prefijo del protocolo; no se documenta comportamiento con otros tipos de imagen.
- Madurez: repositorio de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-Age
- Pesos originales (modelo base): https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Commit de los pesos externos: 2424fdd47412fccc66d91719126b420e9fbd7065
- Paper/blog de linaje (LLaVA-NeXT, Liu et al., 2024): https://llava-vl.github.io/blog/2024-01-30-llava-next/
