# skovnats/sve-t

## Resumen

S.V.E. (Systemic Verification Engineering) es un proyecto de investigación independiente de código abierto centrado en la computación con garantías explícitas: cada resultado numérico debe ir acompañado de una cota de error o un certificado verificable de forma independiente y, cuando esto no es posible, el sistema debe devolver explícitamente "desconocido". Lo desarrolla el Dr. Artiom A. Kovnatsky como proyecto personal, sin afiliación a ningún empleador ni base de código corporativa.

El repositorio `skovnats/sve-t` no contiene un modelo de lenguaje con pesos entrenados, sino un monorepo de software científico: un núcleo de álgebra de fases ("Phase Algebra") implementado en Python y Rust, herramientas de grafos, y un puente opcional sobre PyTorch con módulos como `PhaseLinear`, `PhaseAttention`, `EvidenceGradientGuard`, `PneumaOptimizer` o `TrigFreeRoPE`. La idea matemática central es que una matriz real 2x2 puede representarse como un par de números complejos (fasores) cuyos módulos determinan exactamente sus valores singulares.

Su relevancia actual es metodológica más que de rendimiento: propone un marco para que los pipelines de cálculo y los componentes de aprendizaje automático devuelvan incertidumbre cuantificada y certificados auditables, con resultados medidos (incluidas hipótesis refutadas) documentados en `docs/VALIDATION.md`. El estado declarado por el autor es de software de investigación temprano: la teoría se considera completa, pero la implementación "solo ha comenzado". No hay ficha de modelo, pipeline ni pesos publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal único: monorepo de software con algebra de fases (Python/Rust), herramientas de grafos y puente opcional sobre PyTorch (`PhaseLinear`, `PhaseAttention`, `PneumaOptimizer`) |
| Parametros totales | No disponible (no se publican pesos ni recuento de parametros) |
| Parametros activos | No disponible (no aplica; no se describe una arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card solo indica versiones en ingles y ruso del README) |
| Licencia | S.V.E. Meta-License 5.5 (v6.0 firmada, efectiva 2026-12-22); en HF figura como `license:other` con nombre `sve-meta-license-v6.0` |
| Formato de pesos | No disponible (tamano del repositorio: 0.0 GB) |

## Arquitectura y entrenamiento

El componente matemático central es la Phase Algebra: una matriz real 2x2 se representa como un par de fasores complejos `c₊` y `c₋`, y sus valores singulares son exactamente `|c₊| + |c₋|` y `||c₊| - |c₋||`. Las matrices de mayor dimensión se tratan mediante capas de rotaciones de plano construidas con esos bloques, y el marco se aplica a descomposición en valores singulares (SVD), solvers lineales, grafos, ecuaciones en derivadas parciales y aprendizaje automático. Existe un núcleo numérico en Rust (`cores/sve-svd/pha_core`, `pha_rs`) con un puente PyO3 de búfer crudo y caras en Python (`sve.pha_rs`, `sve.torch.rs`).

El puente de aprendizaje profundo se apoya en PyTorch (BSD-3) e incluye `phase_svd` con autograd, `PhaseLinear`, `PhaseAttention`, `EvidenceGradientGuard`, `PneumaOptimizer`, `SpectralOptimizer`, circulación por bloques, máscara de observación, `observed_gram` (objeto J) y `TrigFreeRoPE`. El repositorio también incluye splines cúbicos de suavizado con estadística REML sobre NumPy, un test de permutación exacto como puerta de evidencia y herramientas de grafos como `BridgeDetector`, `LoopAnomalyDetector`, `HarmonicImputer`, Hodge discreto y LODF de contingencias.

No se documenta ningún entrenamiento de modelo fundacional: no hay número de tokens, composición de dataset, ni fases de RLHF o DPO. La model card sí indica que el desarrollo se ha realizado "con asistencia sustancial de LLM" y que las ramas publicadas (`python`, `rust`, `development`, `lab`) son instantáneas de un repositorio desarrollado en privado y publicadas sin su historial.

## Capacidades

- Cálculo numérico con garantías: SVD exacta por capas de rotaciones de plano, passp oert, clustering, ALS y planificación de circuitos MZI.
- Solvers lineales y certificados de error en dominios como ecuaciones diferenciales parciales (elementos finitos, certificados de Darcy en la rama `lab`).
- Herramientas de grafos: solver enrutado, corrientes y eventos de corte exactos, detección de puentes (Tarjan, Leverage, Ollivier), detección de anomalías en lazos con control FDR, imputación armónica y Laplacianos magnéticos y de conexión.
- Análisis de contingencia en redes (LODF) para simulación de retirada de ramas.
- Puente de aprendizaje profundo para PyTorch, como extra opcional `sve[torch]`, con capas de atención y optimizadores propios.
- Splines cúbicos de suavizado con REML y compatibilidad con `smooth.spline` de R, con test de permutación exacto.
- Servidor MCP público (`https://mcp.sve-t.com/mcp`) que permite a aplicaciones de IA buscar y leer las 68 obras del proyecto, su código y el registro de licencias, en modo solo lectura y sin inicio de sesión.
- No se declara soporte de generación de texto, visión, audio, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Verificación numérica de solvers lineales: incluir la fase algebraica como capa de comprobación en un pipeline de cálculo científico permite obtener además del resultado una cota de error o un certificado independiente, o bien un "desconocido" explícito cuando no se puede acotar.
- Certified machine learning experimental: usar `EvidenceGradientGuard` y `observed_gram` para estudiar cómo se comporta un gradiente cuando se enmascara la observación, con mediciones reproducibles documentadas en `docs/VALIDATION.md`.
- Análisis de fiabilidad de redes: aplicar `BridgeDetector`, `LoopAnomalyDetector` y LODF para localizar ramas críticas y simular contingencias en grafos de transporte o distribución.
- Imputación de datos faltantes en señales sobre grafos: `HarmonicImputer` y Hodge discreto (matricial y libre de matrices, DEC) permiten reconstruir valores ausentes con un operador geométricamente consistente.
- Cadena de procesado de señales ópticas: el modelo de rotaciones de plano y la planificación de circuitos MZI se orientan a diseñar redes de interferómetros con una parametrización exacta en fases.
- Compatibilidad de splines con flujos de R: `smoot speré` en NumPy con REML y `r_compat=True` reproduce `smooth.spline`, útil para migrar análisis estadísticos sin cambiar los números.
- Base de conocimiento para agentes de IA: conectar un agente al servidor MCP para consultar el corpus de 68 trabajos, el código y el registro de licencias con enlaces a la página del PDF, sin escribir en el sistema.
- Estudio de atención alternativa: `PhaseAttention` y `TrigFreeRoPE` sirven como banco de pruebas para arquitecturas de atención y codificación posicional sin trigonometría directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `docs/VALIDATION.md` para resultados medidos, incluidas ideas refutadas, pero no se incluyen cifras en la información proporcionada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni equivalentes, al no tratarse de un modelo de lenguaje evaluable con esos conjuntos.

## Requisitos de hardware

- VRAM para inferencia: no disponible, porque no se publican pesos de modelo. El repositorio figura con 0.0 GB.
- GPU recomendadas: no disponible. El puente PyTorch es opcional (`sve[torch]`) y depende de la carga de trabajo, no de un modelo entrenado.
- Compatibilidad con GPU de consumo: no documentada; el núcleo de cálculo está en Rust y en Python/NumPy, por lo que la ejecución es fundamentalmente de CPU si no se usa el puente PyTorch.
- Despliegue: instalación como paquete Python (`sve[torch]` como extra) más el núcleo Rust, que se compila con `make svd-build` y se valida con `make rust-suite`; el componente de consulta se despliega como servidor MCP en `https://mcp.sve-t.com/mcp`.
- Latencia y throughput: no disponible.
- No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de pesos.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| S.V.E. (skovnats/sve-t) | Software científico: álgebra de fases, grafos, puente PyTorch | No aplica | No aplica | `docs/VALIDATION.md` en el repo | S.V.E. Meta-License 5.5 (v6.0), `license:other` | Hugging Face, Gitea, Codeberg (registro de licencias) |
| Librerías numéricas estándar tipo LAPACK/NumPy | Cálculo y SVD sin certificados de error | No aplica | No aplica | Amplitud de uso y precisión documentada por la propia librería | Licencias BSD/MIT estándar | Muy extendidas |
| Herramientas de aprendizaje con garantías (conformal prediction, intervalos de confianza) | Predicción con cobertura estadística | No aplica | No aplica | Publicaciones académicas por herramienta | Variables | Paquetes de terceros |

No se dispone de comparación directa con otras herramientas del mismo nicho en la información proporcionada, ya que el proyecto no es un modelo con pesos y no hay comunidad ni métricas externas que permitan contrastarlo. Las alternativas de la categoría de predicción conforme o de verificación numérica se indican solo como referencia cualitativa.

## Limitaciones y advertencias

- Como no se publican pesos, este repositorio no puede usarse como modelo de inferencia: no sirve para generación de texto, código ni tareas de visión o de lenguaje.
- La model card declara explícitamente que el software se encuentra en estado de investigación temprana y que la implementación solo ha comenzado.
- Varias ramas (`python`, `rust`, `development`, `lab`) son instantáneas de un repositorio privado, sin historial de commits, y en la rama por defecto (`main` en Hugging Face) están hoy idénticas a `master`.
- La rama `lab` es experimental y su auditoría no está terminada; parte de los resultados descritos (elementos finitos, certificados de Darcy, LP/SPD, ensembles de árboles) procede de esa rama y no debe asumirse como verificada.
- La licencia impone condiciones: uso comercial limitado a §§ 6.9.14 y 10; una persona jurídica no puede ostentar la licencia (§2.1), con matices en §2.2 y §6.9.15; y es share-alike, de modo que lo construido sobre el proyecto debe permanecer igualmente abierto. Debe revisarse el archivo `LICENSE` completo antes de uso comercial.
- El proyecto se publica como técnica previa deliberada para impedir que terceros lo patenten, incluido el autor, lo que condiciona la posibilidad de explotación exclusiva.
- No se especifican sesgos ni idiomas soportados del sistema, y no se declara ningún tipo de evaluación de calidad lingüística.
- El desarrollo se ha hecho con asistencia sustancial de LLM, lo que el autor señala expresamente.
- No hay métricas de latencia, throughput ni de error que permitan estimar el comportamiento en producción.
- El aviso de licencia del repositorio tiene fecha de efectividad 2026-12-22 y el identificador menciona v6.0 frente a "Meta-License 5.5", lo que puede generar ambigüedad de versión; conviene consultar el registro de licencias.
- Cualquier uso de las herramientas de grafos, contingencias o certificados PDE en sistemas críticos requiere validación propia: son resultados de investigación con tests G1-G16, T1-T14 y R1-R7, no certificaciones externas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skovnats/sve-t
- Espejo en Gitea: https://gitea.com/skovnats/sve-t
- Registro de licencias (Codeberg): https://codeberg.org/skovnats/sve-archive/src/branch/master/sve-license-registry
- Servidor MCP público: https://mcp.sve-t.com/mcp
- Instrucciones de conexión al MCP: https://github.com/Opa-Collective/sve-t/tree/master/mcp
- Sitio del autor: https://sve-t.com
- Documento de validación interna del repo: `docs/VALIDATION.md` (referenciado en la model card)
- Notebook de entrada: `notebooks/pha/00_sve_universe_entrypoint.ipynb` (referenciado en la model card)
- Direcciones de investigación: `docs/pha/RESEARCH_VECTORS.md` (referenciado en la model card)
