# Snapkitty/snapfortress-v2

## Resumen

SnapFortress v2 es un proyecto publicado en Hugging Face bajo el identificador `Snapkitty/snapfortress-v2` que, segun su model card, se presenta como una "infraestructura de carrera soberana": un pipeline determinista y auditado criptograficamente que compila documentos curriculares en bruto (por ejemplo, un PDF de curriculum) en un arbol de sintaxis abstracta (AST) verificado y lo proyecta en "personas" adaptadas a distintos contextos profesionales.

Es importante subrayar que no se trata de un modelo de lenguaje en el sentido habitual: no hay pesos, no hay arquitectura transformer, no hay parametros entrenados ni ventana de contexto. El repositorio no contiene artefactos de modelo (safetensors, GGUF ni similares) y la model card describe una herramienta de software compuesta por modulos escritos en Rust, Haskell, Prolog y Lisp. Cualquier evaluacion como modelo de IA generativa carece, por tanto, de sentido tecnico.

Su relevancia actual es marginal dentro del ecosistema de IA open source: cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks y sin documentacion tecnica sobre entrenamiento. La ficha que sigue documenta lo que el autor declara, marcando explicitamente como "no disponible" todo aquello que no puede verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; pipeline de compilacion determinista (Rust, Haskell, Prolog, Lisp) segun la model card |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (con opcion de licencia comercial propietaria); releases anteriores al 2026-10-07 bajo MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

Segun la model card, el sistema se compone de tres modulos. El primero, `career-compiler`, ingiere documentos curriculares y los transforma en un flujo de tokens OCT determinista, que se compila a un AST verificado y se registra en un log WORM llamado Bifrost. El segundo, `persona-engine`, proyecta ese AST en una "superposicion cuantica" de personas contextuales, con un techo de entropia declarado de 0,20 nats. El tercero, `twinmesh`, describe un "gemelo digital soberano" que coevoluciona mediante interaccion diaria y forma una red mesh entre pares con intercambio de conocimiento ponderado por confianza.

No existe entrenamiento en el sentido de machine learning: el autor afirma explicitamente "zero ML drift" porque la ingesta OCT es una clasificacion determinista basada en reglas. No se documentan datos de entrenamiento, tokens procesados, RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal, porque el artefacto no es un modelo de lenguaje. Las garantias declaradas son criptograficas (hash Blake3, firmas Ed25519, cadena WORM) y de determinismo, no de calidad de generacion.

## Capacidades

- Compilacion de documentos curriculares a un AST verificado, segun la descripcion del autor.
- Proyeccion de ese AST en multiples "personas" adaptadas a contextos como entrevista tecnica, entrevista conductual o negociacion salarial.
- Auditoria criptografica de operaciones mediante cadena Bifrost WORM (`career-cli verify-audit`, `export-audit`).
- Funcionamiento local y capacidad de air-gap para la compilacion principal.
- Red mesh de "gemelos digitales" con intercambio de conocimiento ponderado por confianza.
- No se documenta generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes ni capacidades multilingues.

## Casos de uso

- Generacion de curriculos adaptados a una oferta concreta: el pipeline compilaria el curriculum fuente a un AST y lo proyectaria en una persona orientada al puesto, con cada frase trazable a un nodo verificado.
- Preparacion de entrevistas tecnicas: la persona `TechnicalInterview:SystemsArchitecture:Senior` produciria respuestas contextualizadas a partir del AST, sin inventar experiencia no registrada.
- Negociacion salarial: la persona `SalaryNegotiation:StaffEngineer` estructuraria argumentos anclados a logros verificados del AST.
- Auditoria de afirmaciones profesionales: la cadena Bifrost permitiria demostrar que cada afirmacion de un curriculum proviene de un documento fuente registrado.
- Cumplimiento en procesos de seleccion regulados: el determinismo y la ausencia de deriva ML facilitarian la reproducibilidad exigida en auditorias.
- Despliegue en entornos aislados: la capacidad air-gap permitiria operar el compilador sin conexion a la nube, util en sectores con requisitos de confidencialidad.
- Red de gemelos digitales entre profesionales: el modulo TwinMesh permitiria intercambiar conocimiento ponderado por confianza entre pares de una organizacion.

Advertencia: estos casos reflejan lo que declara la model card; no hay evidencia publica de funcionamiento ni demos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se publican pesos ni se ejecuta inferencia neuronal.
- GPU recomendadas: no disponible; el sistema se describe como compilador de software, no como modelo acelerado por GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card menciona una CLI (`career-cli`) y modulos en Rust, Haskell, Prolog y Lisp; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifica ningun modelo de lenguaje comparable, ya que el artefacto no es un modelo neuronal y no publica pesos, benchmarks ni arquitectura de inferencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de pesos, arquitectura transformer, contexto y capacidad de generacion libre; evaluarlo como LLM es un error categorico.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta; ausencia total de validacion externa.
- La model card usa terminologia tecnica de forma no convencional ("superposicion cuantica", "personas cuanticas", "techo de entropia de 0,20 nats") sin definiciones formales ni referencias.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad.
- La licencia AGPL-3.0 impone obligaciones de compartir codigo fuente, incluido el uso en red; el uso comercial propietario requiere licencia aparte de Snapkitty Collective LLC.
- Las releases anteriores al 2026-10-07 conservan licencia MIT para copias ya obtenidas, lo que crea ambiguedad sobre el regimen aplicable a versiones concretas.
- No hay evidencia publica de que los modulos descritos (Rust, Haskell, Prolog, Lisp) existan o funcionen; el repositorio de GitHub enlazado no se ha verificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/snapfortress-v2
- Repositorio GitHub citado: https://github.com/SNAPKITTYWEST/snapfortress-v2
- Perfil del autor en GitHub: https://github.com/SNAPKITTYWEST
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
