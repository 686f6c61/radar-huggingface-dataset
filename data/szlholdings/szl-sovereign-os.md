# SZLHOLDINGS/szl-sovereign-os

## Resumen

SZLHOLDINGS/szl-sovereign-os no es un modelo de inteligencia artificial, sino un espejo en Hugging Face de un repositorio de codigo y documentacion alojado en GitHub (szl-holdings/szl-sovereign-os). La model card lo declara explicitamente: "This is a code-and-docs mirror. It contains no model weights." Por tanto, no existe ningun modelo entrenado, ni pesos, ni arquitectura de red neuronal que evaluar en esta ficha.

El repositorio describe un "operator-kernel" en Python denominado SZL Sovereign OS, con cinco organos (YACHAY, YUYAY, YAWAR, OTel y Khipu), orientado a gobernanza, trazabilidad y "receipts" (evidencias de ejecucion). Se distribuye bajo licencia Apache 2.0 y su proposito declarado es la reproducibilidad historica y la procedencia del codigo fuente, no la inferencia de un modelo generativo.

La relevancia de esta ficha es fundamentalmente negativa: sirve para advertir a desarrolladores e investigadores de que el identificador SZLHOLDINGS/szl-sovereign-os no debe confundirse con un modelo open source. La propia model card indica que el Space standalone de Hugging Face esta retirado ("RETIRED") y que no debe recrearse desde este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: no es un modelo de IA, es un repositorio de codigo y documentacion (kernel en Python) |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio declara no contener pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El contenido del repositorio es codigo fuente en Python (compatible con Python 3.11-3.13, solo biblioteca estandar) que implementa un "operator-kernel" con cinco organos denominados YACHAY, YUYAY, YAWAR, OTel y Khipu, con diseno "fail-closed" (falla de forma segura ante errores). No hay datos de entrenamiento, tokens, dataset, RLHF ni DPO porque no hay modelo.

La model card menciona un prototipo llamado Tinkuy que extiende el kernel con una pagina 3D local en `/tinkuy`, un endpoint de estado de solo lectura y una ruta local opt-in para evaluar adaptadores de revision en CPU de Kimi y Mistral. La propia documentacion aclara que Tinkuy "no es AGI, ni un modelo entrenado, ni un servicio publicamente operativo", y que las peticiones a modelos en vivo requieren la variable de entorno `TINKUY_ALLOW_LOCAL_INFERENCE=1` en una estacion de trabajo, rechazando cargas de trabajo de Ollama existentes, Host/Origin falsificados, IDs de ronda repetidos y multiples pasadas en vivo.

## Capacidades

- No es un modelo generativo: no genera texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling como modelo.
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingues de modelo.
- El repositorio contiene codigo Python con rutas HTTP (`/`, `/healthz`, `/readyz`, `/tinkuy`, `/api/tinkuy/status`, `/api/tinkuy/round`) y un script `health_smoke.py` para comprobar liveness y readiness fail-closed.
- El repositorio declara explicitamente que no es un rehost de codigo de terceros (cita a vLLM, LangGraph, Llama Guard, Mosaic, Lattice, Guidewire, QuantConnect, Zillow, Sigstore, Electricity Maps y UDS como "lideres citados de un trabajo", sin reutilizar su codigo).

## Casos de uso

- Auditoria de procedencia de codigo: el repositorio sirve para verificar el origen y la reproducibilidad historica de un kernel de operadores Python, con commits y hashes trazables en GitHub.
- Evaluacion de gobernanza y trazabilidad: equipos interesados en patrones de "control antes de la accion, evidencia despues" pueden estudiar el diseno fail-closed de los endpoints `/readyz` y las rutas de estado.
- Referencia para diseno de kernels fail-closed: desarrolladores que necesiten implementar readiness checks que fallen de forma segura pueden examinar el codigo y los tests del repositorio.
- Estudio de integracion de adaptadores de revision en CPU: el prototipo Tinkuy documenta como evaluar adaptadores locales de Kimi y Mistral sin conectar un backend GPT-6, manteniendo la identidad del proveedor sin verificar.
- Analisis de limites de honestidad tecnica: la model card enumera explicitamente que esta "SOURCE-IMPLEMENTED", que es "UNAVAILABLE", que es "SIMULATED" y que es "STRUCTURAL-ONLY", lo que sirve como ejemplo de documentacion rigurosa de limitaciones.
- Reproduccion local de tests: con `python -m unittest discover -s tests -v` y `python app.py` (sirve en 0.0.0.0:7860) se puede ejecutar el kernel en local para pruebas, sin que ello establezca un runtime alojado.
- Advertencia para pipelines de seleccion de modelos: util para que equipos que rastrean Hugging Face detecten identificadores que parecen modelos pero son repositorios de codigo, y eviten incluirlos en catalogos de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existe modelo que evaluar, por lo que no hay MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, no hay pesos de modelo que cargar.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: el repositorio se ejecuta como proceso Python local (`python app.py`, puerto 7860 por defecto, configurable con la variable `PORT`). No se distribuye en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.11-3.13, solo biblioteca estandar; el paquete `szl-os` no esta en PyPI y no se ha publicado ningun tag o release.

## Comparativa con modelos similares

No disponible. No hay modelos comparables porque SZLHOLDINGS/szl-sovereign-os no es un modelo de IA. Compararlo con LLM open source de cualquier tamano seria una categoria erronea. La unica comparacion pertinente es con otros repositorios de codigo espejo en Hugging Face, para lo que no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: la model card declara literalmente "This is a code-and-docs mirror. It contains no model weights." Cualquier uso que asuma inferencia es incorrecto.
- El Space standalone de Hugging Face esta retirado ("RETIRED") y la documentacion indica que no debe recrearse desde este repositorio.
- `szl-os` no esta en PyPI; no se ha publicado ningun tag ni release, y el flujo `publish-pypi.yml` solo controla la preparacion de release hasta que exista uno.
- La firma es un hash "STRUCTURAL-ONLY", no una firma criptografica real.
- La actuacion de killinchu es "SIMULATED" (simulada).
- La energia y la ocupacion inmobiliaria son "UNAVAILABLE" (no disponibles); la model card insiste en que nunca se fabrica un julio.
- `szl-quant` es solo paper (paper-only) y `szl-real-estate` no es un MLS.
- El alcance clinico es "UNKNOWN": el extracto no establece que el repositorio sea no clinico ni declara politica para datos de pacientes o PHI.
- La unicidad de Lambda es una conjetura abierta ("Conjecture 1 OPEN").
- Tinkuy no es AGI, ni un modelo entrenado, ni un servicio publicamente operativo.
- Los tests locales y la reproducibilidad no establecen un runtime alojado.
- La licencia Apache 2.0 permite uso comercial del codigo, pero al no haber modelo no hay restricciones de uso de pesos que evaluar; el uso comercial del codigo debe atenerse a los terminos de Apache 2.0 y a la ausencia de garantias.
- El repositorio puede estar desactualizado respecto a GitHub: el espejo es una instantanea tomada el 2026-12-14 y la fuente de verdad es el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-sovereign-os
- GitHub del repositorio espejado: https://github.com/szl-holdings/szl-sovereign-os
- Commit espejado: https://github.com/szl-holdings/szl-sovereign-os/commit/d230966b30351c21325b621ce1ddb1a17d0cff7d
- Organizacion en GitHub: https://github.com/szl-holdings
- Producto: https://a-11-oy.com
- Prueba: https://a11oy.net
- Repositorio canonico de producto/runtime: https://github.com/szl-holdings/a11oy
- Repositorio de plataforma: https://github.com/szl-holdings/platform
- Vertical de inferencia: https://github.com/szl-holdings/a11oy
- Vertical de defensa: https://github.com/szl-holdings/killinchu
- Vertical de seguros: https://github.com/szl-holdings/david-leads
- Vertical quant: https://github.com/szl-holdings/szl-quant
- Vertical inmobiliario: https://github.com/szl-holdings/szl-real-estate
