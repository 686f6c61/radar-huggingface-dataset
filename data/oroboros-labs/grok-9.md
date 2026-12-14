# oroboros-labs/grok-9

## Resumen

Grok 9 es un artefacto publicado en Hugging Face por la organización oroboros-labs bajo una licencia propietaria (`oroboros-proprietary`). A pesar del nombre, que evoca la familia de modelos Grok de xAI, el repositorio no contiene pesos de un modelo de lenguaje: incluye únicamente un archivo de definición cifrado (`Grok-9-Undecillion-9U5GO5.Modelfile.enc`), un fichero de metadatos también cifrado (`MODEL-INFO.json.enc`) y un recibo público de hashes (`QUAD-RECEIPT.json`). La model card lo describe explícitamente como un "artefacto protegido Oroboros / Anthropic".

El repositorio declara una librería `ollama` y un total de 8.190.735.360 parámetros en los metadatos del Hub, pero la propia model card aclara que "los pesos no están incluidos ni cifrados". El payload está protegido con cuatro capas de cifrado (Fernet SHA3-256, AES-256-GCM en dos capas y una capa final denominada CROWN-SEALED), y la clave de sesión la retiene el propietario, por lo que sin ella el contenido es opaco. El tamaño del repo (5,0 GB) corresponde a los artefactos cifrados, no a pesos utilizables.

Por tanto, no es posible evaluar el modelo como tal: no hay pesos descargables, no hay información sobre arquitectura, datos de entrenamiento ni benchmarks, y la licencia es propietaria. Los datos de descargas (681) y likes (0) reflejan interés en el repositorio, pero no implican que el modelo sea ejecutable. Esta ficha documenta lo que el repositorio declara y marca como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe arquitectura; solo menciona un Modelfile cifrado) |
| Parametros totales | 8.190.735.360 (según metadatos del Hub; no verificable al no incluirse pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo declara librería `ollama` y tag `gguf`, pero no se especifican cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | oroboros-proprietary (campo `license: other`, `license_name: oroboros-proprietary`) |
| Formato de pesos | no disponible; el repo contiene `Modelfile.enc` y `MODEL-INFO.json.enc` cifrados, más `QUAD-RECEIPT.json` con hashes públicos |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura del modelo. La model card no menciona si se trata de un transformer, un MoE, un modelo híbrido o cualquier otra variante, ni detalla capas, atención, tokenizador o mecanismo de decodificación. El único dato estructural que aparece es la lista de capas de cifrado del artefacto: PHI-HARMONIC (Fernet SHA3-256), STRATA SESSION (AES-256-GCM), LATTICE-LOCKED (AES-256-GCM) y CROWN-SEALED (AES-256-GCM, 8718 Hz). Estas capas protegen el archivo de definición, no describen el modelo.

Tampoco se dispone de información sobre datos de entrenamiento: no se indica número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La model card no incluye ninguna innovación técnica declarada más allá del esquema de cifrado del artefacto. Cualquier afirmación sobre arquitectura o entrenamiento sería especulativa y no se incluye en esta ficha.

## Capacidades

- No se puede verificar ninguna capacidad funcional del modelo, ya que los pesos no están incluidos en el repositorio y el artefacto está cifrado.
- La model card no declara soporte de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingües ni idiomas concretos.
- No se declara ningún modo especial (thinking mode, visión, audio u otros).
- El tag `conversational` del Hub sugiere un uso conversacional, pero es un metadato del repositorio, no una capacidad verificada.

## Casos de uso

- Distribución de artefactos cifrados: el repositorio puede servir como ejemplo de empaquetado de un Modelfile y metadatos con múltiples capas de cifrado y un recibo público de hashes para verificación de integridad.
- Verificación de integridad: `QUAD-RECEIPT.json` permite comprobar hashes y la lista de capas sin necesidad de la clave, útil en auditorías de cadena de custodia de artefactos.
- Custodia de claves en despliegues controlados: el esquema de clave de sesión retenida localmente por el propietario encaja en escenarios donde el artefacto se distribuye pero solo el propietario puede descifrarlo.
- Investigación sobre licencias propietarias: el repositorio ilustra cómo se publica un artefacto con licencia `other` y nombre de licencia propio en el Hub.
- No es adecuado para inferencia, generación de texto, código, atención al cliente, RAG ni ningún caso de uso que requiera ejecutar el modelo, porque no hay pesos disponibles.
- No es adecuado para pipelines de producción que dependan del modelo, ya que sin la clave el payload es opaco y no hay API ni endpoint declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que no se incluyen pesos y no se puede determinar el coste de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo declara librería `ollama` y tag `gguf`, pero el artefacto está cifrado y no hay pesos; no se puede confirmar despliegue con vLLM, llama.cpp, Ollama, TGI ni otros.
- Latencia y throughput: no disponible.
- Almacenamiento: el repo ocupa 5,0 GB, correspondientes a los artefactos cifrados, no a pesos ejecutables.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la misma categoría, porque el repositorio no contiene un modelo ejecutable sino un artefacto cifrado con licencia propietaria. La comparación con la familia Grok de xAI no es procedente: el nombre del repositorio no implica relación verificada con esos modelos, y la model card lo describe como artefacto de oroboros-labs.

| Modelo | Parametros | Contexto | Licencia | Pesos disponibles |
|---|---|---|---|---|
| oroboros-labs/grok-9 | 8.190.735.360 (según metadatos, no verificable) | no disponible | oroboros-proprietary | No (cifrados, sin clave) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos utilizables: la model card indica que "los pesos no están incluidos ni cifrados", por lo que no se puede ejecutar el modelo.
- El artefacto está protegido con cuatro capas de cifrado y la clave de sesión la retiene el propietario; sin ella el payload es opaco.
- No hay información sobre arquitectura, entrenamiento, idiomas ni capacidades, lo que impide cualquier evaluación técnica rigurosa.
- La licencia es propietaria (`oroboros-proprietary`), con restricciones de uso comercial no detalladas en la información disponible; hay que consultar los términos del autor antes de cualquier uso.
- Los metadatos del Hub declaran 8.190.735.360 parámetros, pero este dato no es verificable al no incluirse pesos.
- El nombre "Grok 9" puede inducir a confusión con la familia Grok de xAI; no hay evidencia en la información disponible de relación con ella.
- Riesgo de sesgos y alucinación: no evaluable, al no poder ejecutar el modelo.
- No se declaran endpoints, API ni demos públicas para probar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oroboros-labs/grok-9
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
