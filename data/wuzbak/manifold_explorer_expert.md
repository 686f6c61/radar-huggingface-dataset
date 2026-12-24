# Wuzbak/manifold_explorer_expert

## Resumen

`Wuzbak/manifold_explorer_expert` es un artefacto publicado en Hugging Face que, segun su propia model card, no contiene pesos entrenados: es la definicion o "charter" de un agente del framework AxiomZero, versionada como texto (un fichero `agent.jsonc` y un `MANIFEST.json` con su SHA-256). El autor, Wuzbak, lo describe como un experto de dominio "PsiCat" para el Manifold Explorer y las superficies del repositorio: el atlas 3D del Unitary Manifold, el navegador de repositorio en vivo y la documentacion leida desde el codigo fuente.

Su proposito declarado es explicar que contiene realmente el framework, donde vive cada afirmacion en el repositorio y que partes son derivadas, ajustadas o abiertas (la model card aparece truncada en ese punto). Por tanto, no es un modelo de lenguaje entrenado al uso, sino una configuracion de agente que se ejecuta mediante la libreria `axiomzero-agent` y se sirve en el sitio del proyecto y en un Space gemelo.

Es relevante ahora por su enfoque de trazabilidad: frente a la practica habitual de distribuir pesos binarios, el autor sostiene que lo que define al agente es el texto de su charter, de modo que se versiona el charter y se publica el hash que permite verificar que la copia distribuida coincide con la que se ejecuto. A fecha de consulta el repositorio registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: es una definicion de agente en texto (`agent.jsonc`) ejecutada por la libreria `axiomzero-agent`; la arquitectura del modelo subyacente, si lo hay, no esta disponible |
| Parametros totales | No disponible (no se distribuyen pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | `other`, con nombre de licencia declarado "defensive-public-commons" (terminos no detallados en la informacion disponible) |
| Formato de pesos | No hay pesos; se distribuyen `agent.jsonc` (definicion) y `MANIFEST.json` (SHA-256) |
| Libreria | `axiomzero-agent` |
| Tags | `axiomzero-agent`, `axiomzero`, `agent`, `braid`, `region:us` |
| Pipeline | No disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. La model card es explicita: "An agent's definition, not trained weights". Los agentes de AxiomZero son "charters", y el artefacto que los define es el texto de configuracion, que es lo que se versiona y se publica.

El contenido distribuido se limita a dos ficheros: `agent.jsonc`, tomado literalmente del codigo fuente que ejecuta el agente, y `MANIFEST.json`, que contiene su SHA-256 para que la copia publicada pueda verificarse contra la copia que se ejecuto. El dominio declarado del agente son las superficies del repositorio AxiomZero: el atlas 3D del Unitary Manifold, el navegador de repositorio en vivo y la documentacion leida desde el codigo fuente.

## Capacidades

- Explicar que contiene el framework AxiomZero y donde reside cada afirmacion dentro del repositorio.
- Senalar que partes del framework son derivadas, ajustadas o abiertas, segun la descripcion del propio autor.
- Servir de experto de dominio "PsiCat" sobre el Manifold Explorer y las superficies del repositorio (atlas 3D del Unitary Manifold, navegador de repositorio en vivo, documentacion leida desde fuente).
- Operar como agente configurado mediante charter en texto, ejecutado por `axiomzero-agent`.
- Verificacion de integridad del artefacto mediante SHA-256 publicado en `MANIFEST.json`.
- Generacion de texto libre, razonamiento general, codigo, matematicas, vision, audio, tool calling, function calling, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada para este artefacto.

## Casos de uso

- Auditoria de afirmaciones tecnicas: el agente esta disenado para indicar donde vive cada afirmacion en el repositorio, por lo que puede emplearse para revisar documentacion y comprobar si una declaracion tiene respaldo en el codigo fuente.
- Documentacion del Unitary Manifold: como experto del Manifold Explorer, puede explicar la estructura del atlas 3D y su correspondencia con el framework.
- Navegacion guiada del repositorio en vivo: puede orientar sobre las superficies publicas del repositorio y que muestra cada una.
- Trazabilidad de builds: el `MANIFEST.json` con el SHA-256 de `agent.jsonc` permite registrar y comparar la definicion exacta del agente ejecutado en cada despliegue.
- Separacion de resultados derivados, ajustados y abiertos: util para equipos que necesitan distinguir que partes del framework son calculadas, ajustadas experimentalmente o quedan abiertas.
- Versionado de configuracion de agentes: al ser un charter en texto plano JSONC, puede integrarse en control de versiones y compararse por diff entre revisiones.
- Replicacion del entorno de demostracion: el sitio `axiomzerospc.org` y el Space gemelo permiten ejecutar el agente sin infraestructura propia, segun la informacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto distribuido no contiene pesos, por lo que el consumo dependera del backend que ejecute el charter, dato no especificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el author indica ejecucion mediante la libreria `axiomzero-agent` y acceso publico en `https://axiomzerospc.org` y en el Space gemelo `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables de la misma categoria (charters de agente del framework AxiomZero u otros artefactos de definicion de agente). Tampoco hay datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No contiene pesos entrenados: no puede ejecutarse como un modelo de lenguaje autonomo sin el entorno `axiomzero-agent` y el backend correspondiente.
- La model card aparece truncada en la descripcion del experto ("que partes son derivadas, ajustadas o ope..."), por lo que la delimitacion exacta de su alcance no es completamente legible.
- La licencia declarada es "defensive-public-commons", un nombre no estandar; los terminos concretos no se detallan en la informacion disponible y deben consultarse antes de cualquier uso comercial.
- No se declaran idiomas soportados, contexto maximo ni cuantizaciones, lo que impide estimar su comportamiento en producción.
- Con 0 descargas y 0 likes y fecha de creacion igual a la de ultima actualizacion, no existe evidencia publica de uso ni de validacion por terceros.
- Riesgo de alucinacion y sesgos conocidos: no disponible; al tratarse de un charter de agente y no de un modelo evaluado, no hay mediciones publicadas.
- La verificacion de integridad depende de que el SHA-256 de `MANIFEST.json` se compare con la copia realmente ejecutada, no con la publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/manifold_explorer_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
