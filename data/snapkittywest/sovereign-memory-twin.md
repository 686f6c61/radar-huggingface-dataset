# SNAPKITTYWEST/sovereign-memory-twin

## Resumen

Sovereign Memory Twin (RMTN, Recurrent Memory Twin Network) es un modelo de generacion de texto publicado por SNAPKITTYWEST, un autor independiente, cuyo proposito declarado no es la generacion libre de texto sino la emision de veredictos sellados criptograficamente (EVIDENCE o SILENCE) sobre documentos financieros y consultas de cumplimiento normativo. Segun la model card, cada veredicto se sella con WORM mediante un hash SHA256 que combina veredicto, puntuacion, consulta y marca temporal, y el modelo opera bajo un umbral de evidencia fijado en score >= 0,42.

El modelo se presenta como parte de un ecosistema mas amplio (orquestador bob-orchestrator en el puerto 7474, puente nativo con IBM i mediante RPGLE/COBOL y DB2, publicacion en una malla NATS bajo el topic snapkitty.bifrost.sealed) y va acompanado de un conjunto de once articulos tecnicos, ocho en Zenodo y tres en LaTeX dentro del repositorio, que cubren kernels formalmente verificados, compiladores con tipos de refinamiento y cotas de entropia de enrutamiento demostradas en Lean 4.

La relevancia del modelo es limitada y muy nichada: cuenta con 18 descargas y 0 likes en el momento de la consulta, y su licencia es una variante AGPL-3.0 propietaria denominada Sovereign Leviathan. La model card no proporciona datos de arquitectura, numero de parametros, longitud de contexto ni resultados de benchmarks, por lo que la evaluacion tecnica convencional no es posible con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card la etiqueta como "custom-architecture" y "Recurrent Memory Twin Network", sin detallar capas ni mecanismo de atencion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | sovereign-leviathan-sl-agpl3-001 (variante basada en AGPL-3.0, con covenant propio) |
| Formato de pesos | no disponible (libreria declarada: transformers; no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La model card describe el sistema como una "Recurrent Memory Twin Network" (RMTN) con arquitectura personalizada, pero no detalla el tipo de bloque (transformer, MoE, SSM o hibrido), el numero de capas, la dimension oculta ni el mecanismo de atencion. Tampoco se especifica el volumen de tokens de entrenamiento ni la composicion del dataset, mas alla de la referencia al corpus SNAPKITTYWEST/sovereign-training-corpus. No se menciona el uso de RLHF, DPO ni ninguna otra fase de alineacion.

El elemento diferencial declarado no es la arquitectura del modelo en si, sino el protocolo que lo envuelve: un umbral de evidencia de 0,42, un formato de salida JSON estricto, la ausencia de un tercer estado (solo EVIDENCE o SILENCE) y el sellado WORM de cada veredicto. La model card vincula este umbral a un articulo tecnico titulado "Sovereign Entropy", que afirma una cota demostrada en Lean 4 de entropia de enrutamiento H(alpha) <= 0,20 nats, junto con un contrato en SPARK Ada y una puerta ERE. Estos materiales no acreditan por si mismos las caracteristicas del modelo publicado, ya que no se aportan pesos verificables ni resultados reproducibles.

## Capacidades

- Emision de veredictos binarios de cumplimiento (EVIDENCE o SILENCE) sobre documentos financieros y consultas de compliance.
- Sellado criptografico de cada salida mediante SHA256 sobre la tupla veredicto, puntuacion, consulta y marca temporal.
- Aplicacion de un umbral de evidencia fijo (score >= 0,42) y de campos obligatorios definidos en el articulo III del Trust Deed.
- Salida en JSON estricto, segun el articulo IV del Trust Deed.
- Enrutamiento de los casos SILENCE a una cola de revision humana, conforme al articulo VI.
- Integracion declarada con IBM i mediante RPGLE/COBOL y DB2, con las operaciones POSTTRAN, REVTRAN y ADJTRAN.
- Publicacion de resultados sellados en la malla NATS bajo el topic snapkitty.bifrost.sealed.
- No se declaran capacidades de codigo general, matematicas, vision, audio, tool calling ni razonamiento multi-paso mas alla del flujo de veredicto descrito.

## Casos de uso

- Validacion de cumplimiento en banca y seguros: el modelo recibe una consulta o un documento financiero y devuelve un veredicto EVIDENCE o SILENCE con hash asociado, lo que permite dejar traza auditable de cada decision sin intervencion manual en el primer filtro.
- Puerta de aprobacion en ERP financiero: integrado en DEVFLOW-FINANCE (Stripe, Prisma, ledger), el veredicto sellado puede condicionar el avance de una transaccion antes de su contabilizacion definitiva.
- Registro inmutable para auditoria: al sellar cada veredicto con SHA256 sobre consulta y marca temporal, el sistema genera evidencia verificable posteriormente por un auditor externo sin necesidad de confiar en los logs de la aplicacion.
- Triaje con derivacion a revision humana: los casos que no alcanzan el umbral de 0,42 se enrutan automaticamente a una cola, lo que reduce la carga de revision a los casos ambiguos y mantiene un registro de los descartados.
- Integracion en sistemas IBM i heredados: mediante el puente RPGLE/COBOL y DB2 declarado, el modelo puede insertarse en flujos de back-office que ya operan sobre DB2 sin reescribir la logica de negocio existente.
- Difusion de resultados a sistemas suscriptores: la publicacion en NATS bajo snapkitty.bifrost.sealed permite que otros servicios consuman los veredictos sellados en tiempo real y actuen en consecuencia.
- Verificacion de integridad en pipelines regulados: el hash WORM sirve como prueba de que un veredicto concreto existia en un instante dado, util en procesos sujetos a retencion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada en las etiquetas del repositorio es "perplexity", sin valor asociado, y no se aportan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no publicarse el numero de parametros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; no puede determinarse sin conocer el tamano del modelo.
- Opciones de despliegue: la libreria declarada es transformers, por lo que el despliegue previsible seria mediante Python con PyTorch. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ni la existencia de pesos en formato GGUF.
- Latencia y throughput: no disponibles.
- Requisitos adicionales declarados: servidor de validacion bob-orchestrator en el puerto 7474, broker NATS y conectividad con IBM i (RPGLE/COBOL, DB2) para el flujo completo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y la naturaleza del sistema (veredicto binario sellado con integracion IBM i) no encaja en las categorias habituales de modelos de proposito general. No se dispone de datos de parametros, contexto ni rendimiento del modelo como para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de especificaciones tecnicas: no se publican parametros, contexto, arquitectura detallada ni formato de pesos, lo que impide evaluar su viabilidad en produccion.
- Sin benchmarks reproducibles: la unica metrica etiquetada es perplejidad, sin valor, y no hay evaluaciones estandar publicadas.
- Idiomas: solo se declara ingles, sin soporte documentado de castellano ni de otras lenguas.
- Riesgo de alucinacion: el diseno mitiga la salida sin evidencia mediante el estado SILENCE y el umbral de 0,42, pero no se aportan datos sobre la tasa de falsos EVIDENCE ni sobre la calibracion del umbral.
- Licencia restrictiva y poco convencional: la licencia sovereign-leviathan-sl-agpl3-001 se basa en AGPL-3.0 pero incorpora un covenant propio (Trust Deed, seis articulos) cuyas condiciones de uso comercial no se detallan en la informacion disponible; debe revisarse el texto completo antes de cualquier despliegue.
- Dependencia de infraestructura propietaria: el flujo completo presupone bob-orchestrator, NATS y, opcionalmente, IBM i con DB2, lo que limita la portabilidad.
- Madurez y adopcion muy bajas: 18 descargas y 0 likes, con un unico autor y sin validacion independiente conocida.
- Fechas de creacion y actualizacion (septiembre y octubre de 2026) posteriores a la mayoria de referencias del ecosistema, lo que refuerza la necesidad de verificar la autenticidad y el contenido real de los pesos antes de usarlos.
- Los articulos citados (GDR-9, LiquidOps, Sovereign Entropy) se presentan como dirigidos a venues como SC/MLSys, PLDI/ICFP y FM/CAV, pero no se aporta confirmacion de aceptacion ni de revision por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SNAPKITTYWEST/sovereign-memory-twin
- Licencia (ancla en el README del modelo): https://huggingface.co/SNAPKITTYWEST/sovereign-memory-twin/blob/main/README.md#license
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/SNAPKITTYWEST/sovereign-training-corpus
- Repositorio sovereign-engine-v2 (referenciado en la model card para los DOIs de Zenodo): no disponible como enlace directo en la informacion proporcionada
- Articulos tecnicos (gdr_kernels.tex, liquidops_kernel.tex, sovereign_entropy.tex): incluidos en el repositorio del modelo, sin URL individual disponible
- Publicaciones en Zenodo (8 papers, 2026-07-01): DOIs no disponibles en la informacion proporcionada
