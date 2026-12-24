# SZLHOLDINGS/szl-governed-norm

## Resumen
`SZLHOLDINGS/szl-governed-norm` es un repositorio de Hugging Face que, pese a estar etiquetado con el pipeline `text-generation`, no contiene pesos de modelo ni codigo fuente ejecutable. Segun la propia model card, auditada el 21 de diciembre de 2026, el repositorio consta de 12 archivos y 645591 bytes dedicados exclusivamente a documentacion, licencia, avisos, recursos graficos y recibos de auditoria. El autor lo clasifica con la etiqueta `szl-kind:card-only`.

El nombre hace referencia a un kernel, no a un modelo de lenguaje: el repositorio actua como puntero hacia la ubicacion real del artefacto, que se distribuye a traves de la libreria `kernels` (version 0.16 o posterior) desde `kernels/SZLHOLDINGS/szl-governed-norm`. La fuente de verdad del codigo es el repositorio de GitHub `szl-holdings/szl-lambda-gate`, cuyo flujo `hf-kernel-publish` compila, verifica mediante `get_kernel` y actualiza este puntero.

Su relevancia hoy es fundamentalmente documental y de gobernanza: sirve como ejemplo de auditoria de artefactos en un espacio de nombres corporativo (401 repositorios auditados en `SZLHOLDINGS/wave-logs`) y advierte a los consumidores de que los commits de este repositorio no corresponden a revisiones del kernel. Cualquier evaluacion tecnica del modelo o kernel debe realizarse en el repositorio de `kernels`, no en este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos ni codigo; segun la model card, el nombre alude a un kernel) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (artwork grafico bajo CC BY 4.0) |
| Formato de pesos | no disponible (no hay pesos; solo documentacion, licencia, avisos, recursos y recibos) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre arquitectura, datos de entrenamiento ni metodologia de ajuste. El unico dato estructurado disponible es que el repositorio ocupa 0.0 GB y contiene 12 archivos (645591 bytes) de documentacion y metadatos, sin codigo ejecutable ni checkpoints.

Segun la model card, el artefacto funcional asociado al nombre es un kernel distribuido mediante la libreria `kernels` (0.16 o posterior), cargable con `get_kernel("SZLHOLDINGS/szl-governed-norm", version=1, trust_remote_code=True)`. La compilacion y publicacion se automatizan en el flujo `hf-kernel-publish` del repositorio `szl-holdings/szl-lambda-gate`. No se describe en la informacion disponible que operacion matematica implementa dicho kernel.

## Capacidades
- No hay capacidades de generacion de texto verificables: el repositorio no contiene un modelo cargable.
- No se ha publicado informacion sobre tool calling, function calling, agentes o razonamiento multi-paso.
- No se ha publicado informacion sobre capacidades multilingues.
- No se ha publicado informacion sobre modos de razonamiento (etiquetas think), vision o audio.
- La unica capacidad tecnica documentada es servir de puntero de descubrimiento para el paquete de kernel publicado en `kernels/SZLHOLDINGS/szl-governed-norm`, con versionado gestionado externamente.

## Casos de uso
- Integracion del kernel en pipelines de PyTorch: si el kernel mantiene el mismo espacio de nombres en el repositorio `kernels`, puede cargarse con `kernels>=0.17.2` y `get_kernel(..., version=1, trust_remote_code=True)`; usar este repositorio solo como punto de entrada documental.
- Auditoria de artefactos en organizaciones: el repositorio y el informe `SZLHOLDINGS/wave-logs` (ruta `mesh/2026-12-21/org-model-audit/`) sirven como metodologia para detectar repositorios sin contenido ejecutable en un espacio de nombres corporativo.
- Verificacion de procedencia en cadena de suministro: permite comprobar que la revision publicada del kernel proviene del flujo `hf-kernel-publish` y no de commits directos al repositorio de modelo.
- Formacion y documentacion interna: util como ejemplo de model card que declara explicitamente la ausencia de pesos para evitar falsos positivos en catalogos automaticos.
- Control de cumplimiento de licencias: la declaracion conjunta de Apache 2.0 para el repositorio y CC BY 4.0 para el artwork permite revisar obligaciones de atribucion y marca registrada en tres archivos (LICENSE, NOTICE y licencia del kit de marca).
- Monitorizacion automatizada de repositorios: el patron `szl-kind:card-only` y la fecha de auditoria en los tags (`szl-audit:2026-12-21`) pueden consumirse como senales en herramientas de inventario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos evaluables y la model card no reporta metricas de ningun tipo.

## Requisitos de hardware
- VRAM para inferencia: no aplica; no hay pesos ni modelo cargable.
- GPU recomendadas: no aplica para este repositorio. El kernel referenciado se distribuye por `kernels`; sus requisitos de GPU y CUDA no constan en la informacion disponible.
- Encaje en GPU de consumo: no aplica. Si el kernel requiere aceleracion, habra que consultar el repositorio `kernels/SZLHOLDINGS/szl-governed-norm` y `szl-holdings/szl-lambda-gate`.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. La unica via documentada es `pip install "kernels>=0.17.2" torch` seguido de `get_kernel` con `trust_remote_code=True`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No hay modelos comparables identificables porque el artefacto no es un modelo de lenguaje y no se reportan parametros, contexto ni rendimiento.

| Criterio | `SZLHOLDINGS/szl-governed-norm` | Alternativas comparables |
|---|---|---|
| Categoria | Repositorio de auditoria / puntero a kernel | no disponible |
| Parametros | no disponibles (sin pesos) | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no reportado | no disponible |
| Licencia | apache-2.0 | no disponible |
| Disponibilidad | Repositorio publico sin descargas ni likes; kernel en `kernels/SZLHOLDINGS/szl-governed-norm` | no disponible |

## Limitaciones y advertencias
- El repositorio no se puede cargar como modelo ni ejecutar como codigo; intentarlo desde este ID es un error de configuracion.
- La etiqueta `text-generation` y la libreria `kernels` en los metadatos pueden inducir a error en catalogos automaticos: el pipeline declarado no refleja la naturaleza del contenido.
- Los commits de este repositorio no son revisiones del kernel; la fuente de verdad es `szl-holdings/szl-lambda-gate`.
- La carga del kernel requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y exige revision previa en entornos de produccion.
- La version del kernel debe fijarse explicitamente (`version=1`), ya que la libreria `kernels` abre una ubicacion distinta y el versionado del flujo de publicacion puede cambiar sin que cambie este repositorio.
- No se han publicado idiomas soportados, sesgos, riesgos de alucinacion ni limitaciones de contexto porque no existe un modelo de lenguaje asociado.
- La licencia apache-2.0 cubre el repositorio; el artwork queda bajo CC BY 4.0 y el logotipo `SZL Orbit` esta sujeto al aviso de marca registrada de `szl-holdings/szl-brand`, por lo que su reutilizacion requiere atencion a esas condiciones.
- El repositorio registra 0 descargas y 0 likes, lo que junto a la ausencia de pesos indica que no ha sido validado por terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-governed-norm
- Repositorio del kernel en Hugging Face: https://huggingface.co/kernels/SZLHOLDINGS/szl-governed-norm
- Fuente de verdad en GitHub: https://github.com/szl-holdings/szl-lambda-gate
- Informe de auditoria (referenciado en la model card): https://huggingface.co/SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-21/org-model-audit/`)
- Licencia del kit de marca: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca registrada: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
- Logotipo referenciado en la model card: https://raw.githubusercontent.com/szl-holdings/szl-brand/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/logos/orbit-v2/suite/szl-icon-32.svg
