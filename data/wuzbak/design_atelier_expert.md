# Wuzbak/design_atelier_expert

## Resumen
`design_atelier_expert` es un artefacto de agente publicado por Wuzbak bajo el paraguas de AxiomZero, no un modelo de lenguaje con pesos entrenados. Su contenido se reduce a un fichero `agent.jsonc` que define el comportamiento de un agente experto en superficies de diseno y vectoriales, junto con un `MANIFEST.json` que registra el hash SHA-256 del fichero para verificar la correspondencia entre la copia publicada y la que se ejecuto.

El agente esta orientado a tareas concretas dentro de la plataforma AxiomZero: planes de diseno y comprobaciones estructurales en el Design Atelier, extrusion 3D, operaciones de nodos y booleanos con fidelidad SVG en el Vector Workbench, manejo de pinceles y capas en el Artist Studio, y renderizado en lienzo en el UM Image Generator. No se publican parametros, arquitectura de red, ventana de contexto ni datos de entrenamiento.

Su relevancia actual es limitada fuera del ecosistema AxiomZero: aparece con cero descargas y cero likes en Hugging Face, con fecha de creacion y actualizacion el 2026-12-24, y no incluye informacion sobre el modelo base que ejecuta la definicion. Cualquier evaluacion tecnica debe partir de que se trata de una configuracion de agente, no de un checkpoint de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de definicion de agente, no checkpoint de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | no dispone de pesos: `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento
La model card indica de forma explicita que se trata de la definicion de un agente y no de pesos entrenados: "An agent's definition, not trained weights". Los agentes de AxiomZero se presentan como charters, es decir, el artefacto que define su identidad es el texto de la definicion, y por eso es ese texto el que se versiona. Los ficheros publicados son `agent.jsonc`, copiado literalmente de la fuente que lo ejecuta, y `MANIFEST.json`, que contiene su SHA-256 para demostrar que la copia publicada coincide con la que se ejecuto.

No se proporciona informacion sobre arquitectura de red, numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La libreria asociada es `axiomzero-agent` y las etiquetas incluyen `axiomzero`, `axiomzero-agent`, `agent` y `braid`.

## Capacidades
- Definicion de agente experto de dominio ("PsiCat domain expert") para superficies de diseno y vectoriales.
- Soporte de planes y comprobaciones estructurales en el Design Atelier, incluida extrusion 3D.
- Operaciones sobre nodos y booleanos del Vector Workbench, con enfasis en fidelidad SVG.
- Gestion de pinceles y capas en el Artist Studio.
- Renderizado en lienzo dentro del UM Image Generator.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes multi-paso o multilingues: no disponibles en la informacion proporcionada.
- No se menciona soporte de etiquetas think ni modo de razonamiento explicito.

## Casos de uso
- Automatizacion de planes de diseno: el agente se usa como experto de dominio para generar planes en el Design Atelier y ejecutar comprobaciones estructurales; es adecuado porque su definicion cubre explicitamente esa superficie.
- Extrusion 3D asistida: se emplea para convertir bocetos o trazados vectoriales en geometria extruida dentro de la misma plataforma, evitando cambiar de herramienta.
- Edicion vectorial con fidelidad SVG: el agente opera nodos y booleanos en el Vector Workbench, lo que resulta util cuando se necesita preservar la fidelidad del SVG original tras las operaciones.
- Ilustracion por capas: en el Artist Studio, el agente puede gestionar pinceles y capas para flujos de pintura digital, un caso coherente con el alcance declarado.
- Render de lienzo en el UM Image Generator: aplicaciones de generacion de imagenes dentro de AxiomZero que requieren control de la composicion sobre un lienzo.
- Verificacion de integridad de despliegues: el `MANIFEST.json` con SHA-256 permite comprobar que el agente publicado en Hugging Face coincide con el que se ejecuta en produccion, util en auditorias de configuracion.
- Integracion en la web de AxiomZero: el agente esta pensado para ejecutarse en https://axiomzerospc.org y en su gemelo en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace), por lo que su uso principal es como componente de esa aplicacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; no se publican pesos ni modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI; la libreria indicada es `axiomzero-agent` y el artefacto se ejecuta en la plataforma AxiomZero (https://axiomzerospc.org) y en su Space gemelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no se conocen modelos comparables en la informacion proporcionada, y el artefacto no es un modelo de pesos sino una definicion de agente, por lo que la comparacion con LLM de la misma categoria no seria homogenea.

| Aspecto | design_atelier_expert | Alternativas comparables |
|---|---|---|
| Naturaleza | Definicion de agente (`agent.jsonc`) | No disponible |
| Parametros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | defensive-public-commons | No disponible |
| Disponibilidad | Publicado en Hugging Face, 0 descargas, 0 likes | No disponible |

## Limitaciones y advertencias
- No es un modelo entrenado: no existen pesos, por lo que no puede evaluarse con benchmarks ni desplegarse como LLM independiente.
- Depende por completo de la plataforma AxiomZero y de la libreria `axiomzero-agent`; fuera de ese entorno el fichero `agent.jsonc` no es ejecutable por si solo.
- No se especifica el modelo base ni el runtime que interpreta la definicion, lo que impide estimar requisitos de hardware, latencia o calidad de salida.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluable sin pesos ni resultados; al tratarse de un agente de dominio, cualquier afirmacion sobre capacidades fuera de las superficies declaradas (Design Atelier, Vector Workbench, Artist Studio, UM Image Generator) debe considerarse no soportada.
- Limitaciones de contexto o idioma: no disponibles; la lista de idiomas no se publica.
- Restricciones de licencia: la licencia es `defensive-public-commons` (campo `license: other`); no se detallan en la model card los terminos exactos para uso comercial, por lo que debe consultarse el texto completo de la licencia antes de cualquier despliegue productivo.
- Caveat de produccion: el artefacto se publico y actualizo el 2026-12-24 con cero descargas y cero likes, y la unica garantia ofrecida es la coincidencia por SHA-256 entre la copia publicada y la ejecutada; no hay garantia de mantenimiento ni de soporte.

## Enlaces
- Hugging Face: https://huggingface.co/Wuzbak/design_atelier_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Plataforma AxiomZero: https://axiomzerospc.org
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
