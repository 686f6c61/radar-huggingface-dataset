# yazack/sourcing-factory

## Resumen

`sourcing-factory` es un repositorio publicado en Hugging Face por el usuario `yazack` que no contiene pesos de un modelo de lenguaje, sino un esqueleto de sistema multi-agente de busqueda y evaluacion de oportunidades de compra. Implementa el patron orquestador–trabajadores documentado por Anthropic en sus articulos sobre sistemas de investigacion multi-agente (2025) y construccion de agentes efectivos (2024), aplicado al dominio de sourcing de productos de consumo "connaisseur".

El principio de diseno es que la mision sea un dato (`missions/*.yaml`), el motor sea codigo delgado (`engine/orchestrateur.py`, unas 200 lineas) y los roles sean ficheros versionados (`roles/*.md`). Anadir una nueva investigacion solo requiere crear un YAML nuevo, sin modificar codigo. El repositorio no publica arquitectura de red neuronal, numero de parametros, longitud de contexto ni licencia.

Es relevante como ejemplo de ingenieria de agentes: separa explicitamente lo que el motor aplica de forma mecanica (puertas de entrada, reglas de parada, presupuestos de tokens, puntuacion ponderada) de lo que se delega al prompt, y documenta con honestidad que el esqueleto no fue ejecutado en la sesion que lo genero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: sistema multi-agente orquestador–trabajadores sobre API de Anthropic (Claude) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles (documentacion y ficheros de rol en frances) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de codigo y YAML, sin pesos) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos. El sistema se organiza en seis capas: especificacion (`missions/*.yaml`), roles (`roles/*.md`, con ficha, contrato de entrada/salida y test de regresion), contrato de intercambio (`schemas/*.json` para ficha-oferta, ficha-calidad, ficha-verificacion y veredicto), motor (`engine/orchestrateur.py`), herramientas (conectores web e historial de precios) y evaluacion/memoria (`eval/`, `memoire/`).

El motor aplica de forma mecanica, sin confiarlo al prompt: puertas de entrada (calidad medible mayor o igual a 16/20 en `fiche-qualite`, conformidad de referencia caracter a caracter y doble fuente con `confirme_par` no nulo), regla de parada y presupuestos de tokens por agente, y una puntuacion ponderada cuyos pesos provienen de `criteres` en la mision. En esta version el peso `signe_statut_social` es 0.00, de modo que el prestigio social no puntua. El rol `evaluateur-qualite` limita cualquier producto cuya reputacion dependa del estatus social, con el caso de regresion `eval/cases/qualite-hype-01.yaml`.

## Capacidades

- Orquestacion multi-agente con patron orquestador–trabajadores y roles versionados en Markdown.
- Busqueda y cualificacion de oportunidades de compra en el dominio de productos de consumo de calidad excelente.
- Evaluacion de calidad medible mediante `fiche-qualite` con umbral de 16/20.
- Verificacion por doble fuente: exige que `confirme_par` sea no nulo.
- Contratos de intercambio tipados en JSON (`schemas/*.json`) entre agentes.
- Presupuestos de tokens por agente y regla de parada controlados por el motor.
- Puntuacion ponderada configurable por mision mediante `criteres`.
- Modo sin API: las capas 1 a 3 funcionan con conversaciones Claude por rol, actuando el usuario como motor.
- Banco de pruebas (`eval/golden-set.yaml`) y memoria acumulativa (`memoire/`).

## Casos de uso

- Sourcing de productos de consumo de alta calidad: una mision YAML define criterios y pesos, y el orquestador lanza trabajadores que producen fichas de oferta, calidad y verificacion hasta cumplir las puertas de entrada.
- Auditoria de afirmaciones de producto: el requisito de doble fuente (`confirme_par` no nulo) y la conformidad de referencia caracter a caracter permiten descartar ofertas con datos no confirmados.
- Filtrado de productos basados en hype: el rol `evaluateur-qualite` y el peso `signe_statut_social: 0.00` bloquean articulos cuyo atractivo sea reputacional y no medible.
- Prototipado rapido de flujos de investigacion: al ser la mision un dato, un equipo puede crear `missions/<nombre>.yaml` y ejecutar sin tocar `engine/orchestrateur.py`.
- Evaluacion de regresiones de agentes: el golden set (`eval/golden-set.yaml`) permite comprobar el comportamiento antes de lanzar una mision real.
- Investigacion academica sobre sistemas multi-agente: el repositorio sirve como referencia reproducible del patron orquestador–trabajadores con separacion explicita entre control mecanico y prompt.
- Integracion en pipelines de compras: los conectores web e historial de precios (capa 5) permiten alimentar el sistema con datos externos y acumular memoria entre misiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica, el sistema no ejecuta inferencia local; depende de la API de Anthropic (`ANTHROPIC_API_KEY`).
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica.
- Despliegue: ejecucion local con Python (`pip install -r requirements.txt`) y llamadas a la API de Claude; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo Claude invocado y del numero de agentes y turnos de la mision.
- Coste: el motor impone presupuestos de tokens por agente, pero no se publican cifras de consumo.

## Comparativa con modelos similares

| Sistema | Naturaleza | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sourcing-factory | Esqueleto de sistema multi-agente sobre API Claude | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| Frameworks de agentes genericos (LangGraph, CrewAI, AutoGen) | Librerias de orquestacion | No aplica | Variables segun proyecto | Publicos y mantenidos |
| Sistemas multi-agente de investigacion de Anthropic (referencia citada) | Descripcion arquitectonica en blog | No disponible | No disponible | Articulo publico |

La comparativa es cualitativa: `sourcing-factory` es un repositorio de codigo de dominio especifico, no un modelo con parametros y benchmarks comparables.

## Limitaciones y advertencias

- El propio autor declara que el esqueleto fue generado y revisado, pero no ejecutado en la sesion que lo produjo (presupuesto de computo 0); antes de una mision real hay que lanzar el golden set, corregir puntos de friccion y reverificar las versiones de `requirements.txt`.
- No se publica licencia: no hay autorizacion explicita para uso comercial ni para redistribucion.
- No se publican idiomas soportados; la documentacion y los ficheros de rol estan en frances.
- Depende de una clave de API de Anthropic y de un modelo Claude no especificado, lo que condiciona coste, latencia y reproducibilidad.
- El dominio esta acotado a productos de consumo "connaisseur" con calidad medible; fuera de ese dominio los roles y umbrales (16/20) pueden no ser adecuados.
- Riesgo de alucinacion en las fichas generadas por los agentes: el diseno lo mitiga con doble fuente y conformidad de referencia, pero no hay datos de evaluacion que lo cuantifiquen.
- Los conectores web e historial de precios son parte del diseno, pero no se documenta su implementacion ni su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/yazack/sourcing-factory
- Referencia citada: Anthropic, "How we built our multi-agent research system" (2025), no se proporciona URL en la informacion disponible.
- Referencia citada: Anthropic, "Building effective agents" (2024), no se proporciona URL en la informacion disponible.
- Badge "Built with ML Intern": https://hf.co/chat?mode=ml-intern
