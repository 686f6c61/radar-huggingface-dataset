# Snapkitty/sovereign-memory-twin

## Resumen

Sovereign Memory Twin (RMTN, Recurrent Memory Twin Network) es un modelo de generacion de texto publicado por SnapKitty West / SNAPKITTYWEST bajo licencia AGPL-3.0. Su proposito declarado no es la generacion libre de texto, sino la emision de veredictos criptograficamente sellados (EVIDENCE o SILENCE) sobre documentos financieros y consultas de cumplimiento normativo. El modelo se presenta como parte de un ecosistema mas amplio (protocolo de sellado WORM, puente IBM i con RPGLE/COBOL/DB2, malla NATS y gobernanza mediante un "Trust Deed" de seis articulos) mas que como un modelo de lenguaje convencional.

La model card no proporciona informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento. El unico dato cuantitativo verificable es el umbral de evidencia (score >= 0.42) y la definicion del sello SHA256 sobre veredicto, puntuacion, consulta y marca temporal. El modelo esta etiquetado como `transformers` con `pipeline_tag: text-generation`, pero tambien como `custom-architecture`, lo que sugiere que la implementacion no sigue un transformer estandar.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de modelo de nicho orientado a trazabilidad y auditoria en entornos financieros regulados, con un diseno que prioriza la ausencia de un tercer estado (solo EVIDENCE o SILENCE) y la derivacion a revision humana cuando no se alcanza el umbral. Con 18 descargas y 0 likes en el momento de la consulta, su adopcion publica es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como `custom-architecture`; nombre declarado Recurrent Memory Twin Network) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | AGPL-3.0 (con licencia comercial propietaria alternativa de Snapkitty Collective LLC) |
| Formato de pesos | no disponible (libreria declarada: transformers; no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La model card describe el modelo como una "Recurrent Memory Twin Network" (RMTN) con arquitectura personalizada, pero no detalla la estructura interna (capas, atencion, mecanismo recurrente, dimensiones ocultas ni numero de parametros). Tampoco se especifica el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. El dataset referenciado es `SNAPKITTYWEST/sovereign-training-corpus`, sin mas informacion publica en la ficha.

El elemento tecnico mas concreto es el protocolo de veredicto: cada salida se sella con SHA256 sobre la concatenacion de veredicto, puntuacion, consulta y marca temporal (WORM, write-once read-many). El umbral de evidencia se fija en 0.42, y por debajo de ese valor la salida es SILENCE, que se enruta a una cola de revision humana (articulo VI del Trust Deed). La model card menciona ademas papers asociados (GDR-9, LiquidOps, Sovereign Entropy) con verificacion formal en Lean 4 y cotas de entropia de routing H(alpha) <= 0.20 nats, pero no queda claro en la informacion disponible si esos trabajos describen el entrenamiento de este modelo concreto o el ecosistema que lo rodea.

## Capacidades

- Emision de veredictos binarios EVIDENCE o SILENCE sobre consultas de cumplimiento y documentos financieros, sin tercer estado posible.
- Sellado criptografico WORM de cada veredicto mediante SHA256(veredicto | score | query | timestamp).
- Salida en JSON estricto segun el articulo IV del Trust Deed.
- Aplicacion de un umbral de evidencia fijo (score >= 0.42) para decidir entre EVIDENCE y SILENCE.
- Enrutamiento automatico de casos SILENCE a una cola de revision humana.
- Integracion declarada con IBM i mediante RPGLE/COBOL y DB2 (transacciones POSTTRAN, REVTRAN, ADJTRAN).
- Publicacion de veredictos sellados en la malla NATS, topico `snapkitty.bifrost.sealed`.
- Integracion con el servidor de validacion bob-orchestrator en el puerto 7474.
- Soporte unicamente del idioma ingles.
- No se declaran capacidades de tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de cumplimiento financiero: el modelo recibe una consulta de cumplimiento y devuelve un veredicto sellado EVIDENCE o SILENCE, adecuado para auditorias porque cada respuesta es verificable criptograficamente.
- Conciliacion de transacciones en IBM i: mediante la integracion RPGLE/DB2 declarada, puede evaluar registros POSTTRAN, REVTRAN y ADJTRAN y emitir veredictos trazables sobre su validez.
- Generacion de registros de auditoria inmutables: el sellado WORM con SHA256 permite archivar cada decision con su puntuacion y marca temporal, util en entornos con requisitos de no repudio.
- Enrutamiento de casos dudosos a revision humana: cuando la puntuacion no alcanza 0.42, el modelo emite SILENCE y deriva el caso a una cola, lo que encaja en flujos de trabajo con supervision obligatoria.
- Publicacion de eventos sellados en una malla de mensajeria: la integracion con NATS (`snapkitty.bifrost.sealed`) permite que otros sistemas consuman veredictos verificables en tiempo real.
- Validacion en pipelines de CI/CD financieros: a traves del servidor bob-orchestrator en el puerto 7474, puede actuar como paso de validacion que bloquea o aprueba operaciones segun el veredicto sellado.
- Integracion con ERP (DEVFLOW-FINANCE, Stripe, Prisma): el modelo puede emitir veredictos sobre operaciones del ERP y dejar constancia sellada de cada decision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada es `perplexity` en las etiquetas de la model card, sin valor numerico asociado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni tamano del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `transformers`; no se confirman soporte de vLLM, llama.cpp, Ollama ni TGI. Se mencionan integraciones propietarias (bob-orchestrator en puerto 7474, NATS, IBM i).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos publicos comparables con un protocolo de veredicto binario sellado y gobernanza mediante Trust Deed; las alternativas habituales de clasificacion o moderacion (por ejemplo, clasificadores de cumplimiento basados en transformers estandar) no comparten el diseno de sellado WORM ni la integracion con IBM i.

## Limitaciones y advertencias

- Ausencia total de datos tecnicos publicos: sin parametros, contexto, arquitectura detallada ni composicion del dataset, es imposible evaluar rendimiento o coste de despliegue.
- Riesgo de alucinacion no cuantificado: el modelo declara un protocolo de evidencia, pero la model card no documenta como se valida la veracidad de la evidencia subyacente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitacion idiomatica: solo se declara soporte de ingles.
- Licencia AGPL-3.0: el uso en red obliga a compartir el codigo fuente; para uso comercial propietario se requiere una licencia separada de Snapkitty Collective LLC (contacto A.parr@belespritdaccord.uk).
- Dependencia de ecosistema propietario: las integraciones (bob-orchestrator, NATS, IBM i, DEVFLOW-FINANCE) no son estandar y pueden no estar disponibles publicamente.
- Adopcion marginal: 18 descargas y 0 likes, sin evidencia de uso en produccion por terceros.
- Caveat para produccion: el umbral fijo de 0.42 y la ausencia de un tercer estado implican que cualquier caso por debajo del umbral se convierte en SILENCE, lo que puede generar volumen elevado de revision humana si la distribucion de consultas no esta calibrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/sovereign-memory-twin
- Dataset referenciado: https://huggingface.co/datasets/SNAPKITTYWEST/sovereign-training-corpus
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
- Papers mencionados (Zenodo, publicados el 2026-07-01): PIRTM, octonions, Coxeter/Weyl, PH-DAE, EmojiScript, Goldilocks, Resonance disclosure, DMZ F2 decomposition; los DOIs se indican en el README de sovereign-engine-v2 (no se proporciona URL directa en la informacion disponible).
- Papers in-repo (LaTeX): gdr_kernels.tex, liquidops_kernel.tex, sovereign_entropy.tex (sin URL directa en la informacion disponible).
