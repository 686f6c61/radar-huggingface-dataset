# Snapkitty/woz-vault

## Resumen

WOZ Vault es un repositorio alojado en Hugging Face bajo el identificador `Snapkitty/woz-vault` que, segun su model card, no contiene un modelo de aprendizaje automatico sino una infraestructura de gestion de claves criptograficas sobre hardware. El autor lo describe como una "hardware key vault" (boveda de claves por hardware) para infraestructura soberana, con pares de claves Ed25519 sellados durante una ceremonia, un registro de accesos WORM (write once, read many, es decir, solo anadible) y capacidad de borrado remoto. El proyecto se atribuye a Ahmad Ali Parr bajo la licencia Sovereign Source License v1.0 y se distribuye con codigo fuente en GitHub.

La relevancia de esta ficha es principalmente aclaratoria: el artefacto aparece indexado en Hugging Face con etiquetas propias de un modelo (`cryptography`, `python`, `snapkitty`), pero no se documenta ninguna arquitectura neuronal, ningun conjunto de pesos, ningun tokenizador ni ningun proceso de entrenamiento. No hay pipeline declarado, no hay idiomas soportados y el contador de descargas y de "likes" es cero en el momento de la consulta. Cualquier evaluacion como modelo de lenguaje carece de base tecnica en la informacion disponible.

Por tanto, esta ficha se limita a describir lo que el autor declara (un componente de seguridad criptografica) y marca de forma explicita como "no disponible" todos los parametros propios de un modelo de IA. Se recomienda a desarrolladores e investigadores no tratar este repositorio como un modelo desplegable y verificar directamente el codigo del repositorio de GitHub antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se describe arquitectura de red neuronal; el autor lo presenta como una boveda de claves por hardware) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Sovereign Source License v1.0 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | No disponible (no se declaran safetensors, GGUF ni ningun otro formato de pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card describe un componente de seguridad: un par de claves Ed25519 "soberano" sellado en ceremonia, un registro de accesos WORM de solo anadicion y una capacidad de borrado remoto sellado. El sello se representa con la secuencia de simbolos "Ω↺Ψ↺Δ↺Λ↺Σ↺Φ↺α".

Tampoco se documentan innovaciones tecnicas propias de modelos generativos (atencion lineal, decodificacion especulativa, mezcla de expertos, SSM hibridos). El unico elemento criptografico concreto mencionado es el uso de firmas Ed25519, un esquema de firma digital sobre curva Edwards25519 ampliamente estandarizado. No hay evidencia en la informacion proporcionada de que exista un proceso de entrenamiento asociado al repositorio.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas, vision o audio.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingues; el campo de idiomas figura como no disponible.
- La unica funcionalidad descrita es la gestion de claves Ed25519, el registro WORM de accesos y el borrado remoto, presentados como caracteristicas de seguridad de una boveda de claves.

## Casos de uso

- Gestion de claves de firma para infraestructura propia: el componente declararia pares Ed25519 sellados en ceremonia, utilizables para firmar artefactos o autenticar servicios, segun la descripcion del autor.
- Auditoria de accesos: el registro WORM de solo anadicion permitiria reconstruir quien accedio a las claves y cuando, sin posibilidad de reescritura segun la model card.
- Respuesta ante compromiso: la capacidad de borrado remoto sellado se presenta como mecanismo de revocacion ante perdida o robo del hardware.
- Custodia de material criptografico en entornos aislados: el enfasis en acceso "solo soberano" sugiere un despliegue en infraestructura controlada por el operador, no en servicios gestionados de terceros.
- Verificacion de integridad en pipelines de publicacion: las firmas Ed25519 podrian emplearse para validar artefactos antes de su despliegue, si el repositorio de GitHub confirma esa funcionalidad.
- Evaluacion de proveedores de seguridad: util para equipos que comparan soluciones de custodia de claves, siempre que se audite el codigo fuente y la licencia antes de adoptarlo.

En todos los casos, estos usos se derivan unicamente de las afirmaciones de la model card; no hay documentacion tecnica, pruebas ni benchmarks que los respalden en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y tampoco metricas de rendimiento criptografico (latencia de firma, throughput de verificacion, coste del registro WORM).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se declaran pesos ni modelo neuronal.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el artefacto no es un modelo servible por estos motores.
- Latencia y throughput: no disponibles.
- El unico requisito implicito es hardware capaz de custodiar claves y ejecutar el codigo del repositorio de GitHub, cuyo detalle no se especifica en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada, y el artefacto no encaja en la categoria de modelo de lenguaje. Como referencia de categoria funcional (custodia de claves), podrian citarse soluciones como HSM comerciales o gestores de secretos open source, pero no se aportan datos de comparacion verificables en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene, segun la informacion disponible, un modelo de IA: no hay pesos, tokenizador, arquitectura ni evaluaciones. No debe tratarse como un modelo desplegable.
- La licencia Sovereign Source License v1.0 es una licencia personalizada; deben revisarse sus terminos completos antes de cualquier uso comercial, ya que la etiqueta `license: other` de Hugging Face no aclara los permisos.
- La model card incluye una imagen remota alojada en un dominio de terceros (`sovereign-analytics.snapkittywest.workers.dev`), lo que implica una peticion de red externa al visualizar la pagina; conviene tenerlo en cuenta en entornos con politicas estrictas de privacidad.
- No hay evidencia de auditoria de seguridad independiente del codigo criptografico; afirmaciones como "no unauthorized extraction" o "remote wipe" no estan respaldadas por documentacion tecnica en la informacion disponible.
- El contador de descargas y de "likes" es cero, y no hay pipeline ni idiomas declarados: la madurez y el mantenimiento del proyecto no pueden evaluarse con los datos disponibles.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de contexto porque el artefacto no es un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/woz-vault
- Codigo fuente en GitHub: https://github.com/SNAPKITTYWEST/woz-vault
- Texto completo de la licencia: https://huggingface.co/Snapkitty/woz-vault/blob/main/LICENSE
- Imagen de canario referenciada en la model card: https://sovereign-analytics.snapkittywest.workers.dev/canary/woz-vault
